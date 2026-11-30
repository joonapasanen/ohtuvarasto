import math

from flask import Flask, abort, redirect, render_template, request, url_for

from varasto import Varasto


app = Flask(__name__)
app.config["WAREHOUSES"] = []


def render_index(error=None):
    return render_template(
        "index.html", warehouses=app.config["WAREHOUSES"], error=error
    )


def parse_number(value):
    try:
        number = float(value)
    except ValueError:
        return None
    return number if math.isfinite(number) else None


@app.get("/")
def index():
    return render_index()


@app.post("/warehouses")
def create_warehouse():
    name = request.form.get("name", "").strip()
    capacity = parse_number(request.form.get("capacity", ""))
    if not name:
        return render_index("Warehouse name cannot be empty.")
    if capacity is None:
        return render_index("Capacity must be a number.")

    app.config["WAREHOUSES"].append(
        {"name": name, "warehouse": Varasto(capacity)}
    )
    return redirect(url_for("index"))


def get_warehouse(warehouse_id):
    warehouses = app.config["WAREHOUSES"]
    if warehouse_id >= len(warehouses):
        abort(404)
    return warehouses[warehouse_id]["warehouse"]


def apply_operation(warehouse, action, amount):
    if action == "add":
        warehouse.lisaa_varastoon(amount)
    else:
        warehouse.ota_varastosta(amount)


@app.post("/warehouses/<int:warehouse_id>")
def update_warehouse(warehouse_id):
    warehouse = get_warehouse(warehouse_id)
    action = request.form.get("action")
    if action not in {"add", "take"}:
        abort(400)

    amount = parse_number(request.form.get("amount", ""))
    if amount is None:
        return render_index("Amount must be a number.")

    apply_operation(warehouse, action, amount)
    return redirect(url_for("index"))


@app.post("/warehouses/<int:warehouse_id>/delete")
def delete_warehouse(warehouse_id):
    warehouses = app.config["WAREHOUSES"]
    if warehouse_id >= len(warehouses):
        abort(404)
    warehouses.pop(warehouse_id)
    return redirect(url_for("index"))


if __name__ == "__main__":
    app.run()
