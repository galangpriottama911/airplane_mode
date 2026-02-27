import frappe

def send_rent_reminders():
    settings = frappe.get_single("Shop Settings")

    if not settings.enable_rent_reminders:
        return

    shops = frappe.get_all(
        "Airport Shop",
        filters={"status": "Occupied"},
        fields=["name", "tenant"]
    )

    for shop in shops:
        tenant_email = frappe.db.get_value("Tenant", shop.tenant, "email")

        if tenant_email:
            frappe.sendmail(
                recipients=tenant_email,
                subject="Monthly Rent Reminder",
                message=f"Your rent for shop {shop.name} is due this month."
            )