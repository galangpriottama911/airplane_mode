import frappe
import random


def execute():
    tickets = frappe.get_all(
        "Airplane Ticket",
        filters={"seat": ["in", ["", None]]},
        fields=["name"]
    )

    for ticket in tickets:
        doc = frappe.get_doc("Airplane Ticket", ticket.name)

        random_number = random.randint(1, 99)
        random_letter = random.choice(['A', 'B', 'C', 'D', 'E'])

        doc.seat = f"{random_number}{random_letter}"
        doc.db_update()

    frappe.db.commit()