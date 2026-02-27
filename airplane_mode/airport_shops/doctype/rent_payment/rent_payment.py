# Copyright (c) 2026, gatama and contributors
# For license information, please see license.txt

import frappe
from frappe.model.document import Document


class RentPayment(Document):

    def validate(self):
        self.set_shop_details()

    def set_shop_details(self):
        if not self.airport_shop:
            return

        shop = frappe.get_doc("Airport Shop", self.airport_shop)

        # Auto fill tenant
        self.tenant = shop.tenant

        # Auto fill rent amount
        if not shop.monthly_rent:
            frappe.throw(f"Monthly Rent belum diisi di Airport Shop {shop.name}")

        self.amount = shop.monthly_rent


# Scheduler: Rent Reminder

def send_rent_reminders():
    settings = frappe.get_single("Shop Settings")

    # Cek apakah reminder diaktifkan
    if not settings.enable_rent_reminders:
        return

    unpaid_rents = frappe.get_all(
        "Rent Payment",
        filters={"status": "Unpaid"},
        fields=["name", "tenant", "amount"]
    )

    for rent in unpaid_rents:
        tenant_email = frappe.db.get_value("Tenant", rent.tenant, "email")

        if tenant_email:
            frappe.sendmail(
                recipients=[tenant_email],
                subject="Rent Payment Reminder",
                message=f"""
                Dear Tenant,<br><br>
                Your rent payment of {rent.amount} is still unpaid.<br>
                Please make the payment at the earliest.<br><br>
                Regards,<br>
                Airport Management
                """
            )