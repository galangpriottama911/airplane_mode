# Copyright (c) 2026, gatama and contributors
# For license information, please see license.txt

import frappe
from frappe.website.website_generator import WebsiteGenerator
from frappe.utils import slug


class AirportShop(WebsiteGenerator):

    def validate(self):
        # Auto-generate route kalau belum ada
        if not self.route:
            self.route = f"shops/{slug(self.shop_name)}"

    def before_insert(self):
        # Set default rent dari Shop Settings kalau belum diisi
        settings = frappe.get_single("Shop Settings")

        if not self.monthly_rent:
            self.monthly_rent = settings.default_rent_amount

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
        }, update_modified=False)