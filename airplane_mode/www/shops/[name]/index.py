import frappe

def get_context(context):
    context.base_template = None
    context.no_header = True
    context.no_breadcrumbs = True

    name = frappe.request.path.split("/")[-1]
    context.shop = frappe.get_doc("Airport Shop", name)