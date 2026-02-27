import frappe

def execute(filters=None):
    columns = [
        {
            "label": "Airline",
            "fieldname": "airline",
            "fieldtype": "Data",
            "width": 200
        },  
        {
            "label": "Revenue",
            "fieldname": "total_revenue",
            "fieldtype": "Data", 
            "width": 150
        }
    ]

    data = frappe.db.sql("""
        SELECT
            ap.airline AS airline,
            SUM(at.total_amount) AS total_revenue
        FROM
            `tabAirplane Ticket` at
        JOIN
            `tabAirplane Flight` af ON at.flight = af.name
        JOIN
            `tabAirplane` ap ON af.airplane = ap.name
        WHERE
            at.docstatus = 1
        GROUP BY
            ap.airline
        ORDER BY
            total_revenue DESC
    """, as_dict=True)

    total = sum(d["total_revenue"] for d in data)

    # Format angka tanpa IDR
    for d in data:
        d["total_revenue"] = f"{d['total_revenue']:,.2f}"

    chart_labels = [d["airline"] for d in data]
    chart_values = [float(d["total_revenue"].replace(",", "")) for d in data]

    # Tambahkan baris Total (bold hitam)
    data.append({
        "airline": "<b>Total</b>",
        "total_revenue": f"<b>{total:,.2f}</b>"
    })

    report_summary = [
        {
            "label": "Total Revenue",
            "value": total,
            "indicator": "Green",
            "datatype": "Float"
        }
    ]

    chart = {
        "data": {
            "labels": chart_labels,
            "datasets": [
                {
                    "name": "Revenue",
                    "values": chart_values
                }
            ]
        },
        "type": "donut"
    }

    return columns, data, None, chart, report_summary