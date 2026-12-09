"""Render the operations dashboard from data/shipments.csv into the site template."""
import csv
from pathlib import Path
from string import Template

SITE = Path("site")
PAGE = Template(Path("templates/shipments.html").read_text())


def main():
    with open("data/shipments.csv", newline="") as handle:
        rows = list(csv.DictReader(handle))
    total = round(sum(float(row["weight_kg"]) for row in rows), 1)
    express = sum(1 for row in rows if row["service"] == "express")
    kpis = ('<div class="kpis"><div class="kpi"><div class="label">Shipments</div><div class="value">' + str(len(rows)) + '</div></div>'
            '<div class="kpi"><div class="label">Total weight</div><div class="value">' + str(total) + ' kg</div></div>'
            '<div class="kpi"><div class="label">Express</div><div class="value">' + str(express) + '</div></div></div>')
    toolbar = ('<div class="toolbar"><button data-status="all" class="on">All</button>'
               '<button data-status="delivered">Delivered</button><button data-status="in transit">In transit</button>'
               '<button data-status="pending">Pending</button></div>')
    table = ['<table><thead><tr><th data-key="tracking">Tracking</th><th data-key="carrier">Carrier</th>'
             '<th data-key="service">Service</th><th data-key="status">Status</th><th data-key="weight">Weight</th><th>Date</th></tr></thead><tbody>']
    for row in rows:
        status = row["status"]
        table.append('<tr data-tracking="' + row["tracking"] + '" data-carrier="' + row["carrier"] + '" data-service="' + row["service"]
                     + '" data-status="' + status + '" data-weight="' + row["weight_kg"] + '"><td>' + row["tracking"] + '</td><td>' + row["carrier"]
                     + '</td><td>' + row["service"] + '</td><td><span class="badge ' + status.replace(" ", "-") + '">' + status + '</span></td><td class="num">'
                     + row["weight_kg"] + ' kg</td><td>' + row["date"] + '</td></tr>')
    table.append('</tbody></table>')
    body = ("<h1>Northline Freight operations dashboard</h1>"
            '<p class="lead">Today\'s shipment log. Click a column header to sort, filter by status above.</p>'
            + kpis + toolbar + ''.join(table))
    SITE.mkdir(exist_ok=True)
    (SITE / "index.html").write_text(PAGE.substitute(body=body, title="Northline Freight: shipment log"))
    missing = [row["tracking"] for row in rows if row["tracking"] not in (SITE / "index.html").read_text()]
    if missing:
        raise SystemExit("Dashboard is missing shipments: " + ", ".join(missing[:5]))
    print("Built the dashboard: " + str(len(rows)) + " shipments")


if __name__ == "__main__":
    main()
