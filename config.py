import csv
import numpy as np
import matplotlib.pyplot as plt

GROUP_NO = 12
DISCOUNT_PCT = 5 + GROUP_NO  # 17% discount
TAX_PCT = 10  # 10% tax

PRODUCTS_FILE = "products.csv"
INVOICES_FILE = "invoices.csv"
REPORT_FILE = "billing_report.txt"

DEFAULT_PRODUCTS = {
    "P01": ("Pen", 50.0),
    "P02": ("Notebook", 180.0),
    "P03": ("Pencil", 25.0),
    "P04": ("Marker", 90.0),
}

def save_products(products):
    f = open(PRODUCTS_FILE, "w", newline="",)
    writer = csv.writer(f)
    writer.writerow(["code", "name", "price"])
    for code, (name, price) in products.items():
        writer.writerow([code, name, price])
    f.close()


def init_invoices_file():
    f = open(INVOICES_FILE, "w", newline="")
    writer = csv.writer(f)
    writer.writerow(["code", "name", "qty", "total"])
    f.close()


def load_products():
    products = {}
    f = open(PRODUCTS_FILE, "r", newline="")
    for row in csv.DictReader(f):
        products[row["code"]] = (row["name"], float(row["price"]))
    f.close()
    return products

def load_invoices():
    records = []
    f = open(INVOICES_FILE, "r", newline="")
    for row in csv.DictReader(f):
        records.append({
            "code": row["code"],
            "name": row["name"],
            "qty": int(row["qty"]),
            "total": float(row["total"]),
        })
    f.close()
    return records


def save_invoice_line(code, name, qty, total):
    f = open(INVOICES_FILE, "a", newline="")
    writer = csv.writer(f)
    writer.writerow([code, name, qty, round(total, 2)])
    f.close()


def show_stats(records):
    if len(records) == 0:
        print("No sales yet.")
        return

    totals = np.array([r["total"] for r in records])
    print("Total sales :", round(float(np.sum(totals)), 2))
    print("Average sale:", round(float(np.mean(totals)), 2))
    print("Highest sale:", round(float(np.max(totals)), 2))

    qty_map = {}
    for r in records:
        qty_map[r["name"]] = qty_map.get(r["name"], 0) + r["qty"]
    best = max(qty_map, key=qty_map.get)
    print("Best seller :", best, f"({qty_map[best]} sold)")


def save_report_and_charts(records):
    if len(records) == 0:
        print("No sales to export.")
        return

    totals = np.array([r["total"] for r in records])
    f = open(REPORT_FILE, "w",)
    f.write(f"Group {GROUP_NO} Billing Report\n")
    f.write(f"Total Sales: {np.sum(totals):.2f}\n")
    f.write(f"Average    : {np.mean(totals):.2f}\n")
    f.write(f"Max Sale   : {np.max(totals):.2f}\n")
    f.close()

    names = [r["name"] for r in records]
    vals = [r["total"] for r in records]

    plt.bar(names, vals)
    plt.title("Sales by Item")
    plt.savefig("bar_chart.png")
    plt.close()

    plt.plot(range(1, len(vals) + 1), vals, marker="o")
    plt.title("Sales Trend")
    plt.savefig("line_chart.png")
    plt.close()

    print("Saved billing_report.txt, bar_chart.png, line_chart.png")