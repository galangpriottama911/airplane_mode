import frappe

def get_context(context):
    context.base_template = None
    context.no_header = True
    context.no_breadcrumbs = True

    context.shops = frappe.get_all(
        "Airport Shop",
        fields=["name", "shop_name", "airport", "monthly_rent"]
    )