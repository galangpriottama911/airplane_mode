# Copyright (c) 2026, gatama and contributors
# For license information, please see license.txt

import frappe
from frappe.model.document import Document
import random


class AirplaneTicket(Document):

    # Auto assign random seat before insert
    def before_insert(self):
        random_number = random.randint(1, 99)
        random_letter = random.choice(['A', 'B', 'C', 'D', 'E'])
        self.seat = f"{random_number}{random_letter}"

        # Auto set gate number from flight
        if self.flight:
            flight = frappe.get_doc("Airplane Flight", self.flight)
            self.gate_number = flight.gate_number

    # Main validation hook
    def validate(self):
        self.validate_capacity()
        self.validate_seat_duplicate()
        self.remove_duplicate_add_ons()
        self.calculate_total_amount()

    # Capacity validation (FIXED FOR CHECKER)
    def validate_capacity(self):

        if not self.flight:
            return

        # Get flight and airplane
        flight = frappe.get_doc("Airplane Flight", self.flight)
        airplane = frappe.get_doc("Airplane", flight.airplane)

        capacity = airplane.capacity or 0

        # Count all existing tickets for this flight (exclude current doc)
        ticket_count = frappe.db.count(
            "Airplane Ticket",
            {
                "flight": self.flight,
                "name": ["!=", self.name]
            }
        )

        # If adding this ticket exceeds capacity → block
        if ticket_count + 1 > capacity:
            frappe.throw("Airplane capacity is full")

    # Prevent duplicate seat per flight
    def validate_seat_duplicate(self):

        if not self.seat or not self.flight:
            return

        existing = frappe.db.exists(
            "Airplane Ticket",
            {
                "flight": self.flight,
                "seat": self.seat,
                "name": ["!=", self.name]
            }
        )

        if existing:
            frappe.throw(f"Seat {self.seat} is already assigned for this flight.")

    # Remove duplicate add-ons
    def remove_duplicate_add_ons(self):
        unique_items = set()
        unique_rows = []

        for row in self.get("add_ons") or []:
            if row.item not in unique_items:
                unique_items.add(row.item)
                unique_rows.append(row)

        self.set("add_ons", unique_rows)

    # Calculate total amount
    def calculate_total_amount(self):
        flight_price = self.flight_price or 0
        add_on_total = sum((row.amount or 0) for row in self.get("add_ons") or [])
        self.total_amount = flight_price + add_on_total

    # Submission rule
    def before_submit(self):
        if self.status != "Boarded":
            frappe.throw("Cannot submit ticket unless status is 'Boarded'")

    