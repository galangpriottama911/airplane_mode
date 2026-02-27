# Copyright (c) 2026, gatama and contributors
# For license information, please see license.txt

import frappe
from frappe.website.website_generator import WebsiteGenerator


class AirplaneFlight(WebsiteGenerator):

    def on_submit(self):
        self.status = "Completed"

    def on_update(self):
        if self.has_value_changed("gate_number"):
            frappe.enqueue(
                "airplane_mode.airplane_mode.doctype.airplane_flight.airplane_flight.update_ticket_gates",
                flight=self.name
            )


def update_ticket_gates(flight):
    flight_doc = frappe.get_doc("Airplane Flight", flight)

    tickets = frappe.get_all(
        "Airplane Ticket",
        filters={"flight": flight},
        fields=["name"]
    )

    for t in tickets:
        frappe.db.set_value(
            "Airplane Ticket",
            t.name,
            "gate_number",
            flight_doc.gate_number
        )