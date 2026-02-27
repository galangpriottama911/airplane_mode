# Copyright (c) 2026, gatama and contributors
# For license information, please see license.txt

import frappe
from frappe.model.document import Document


class AirportShop(Document):

    def after_save(self):
        self.update_airport_counts()

    def on_trash(self):
        self.update_airport_counts()

    def update_airport_counts(self):
        if not self.airport:
            return

        total = frappe.db.count("Airport Shop", {"airport": self.airport})
        occupied = frappe.db.count("Airport Shop", {
            "airport": self.airport,
            "status": "Occupied"
        })
        available = frappe.db.count("Airport Shop", {
            "airport": self.airport,
            "status": "Available"
        })

        frappe.db.set_value("Airport", self.airport, {
            "total_shops": total,
            "occupied_shops": occupied,
            "available_shops": available
        })