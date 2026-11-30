import pytest

from app import app


@pytest.fixture
def client():
    app.config["WAREHOUSES"].clear()
    app.config["TESTING"] = True
    return app.test_client()


def test_front_page_shows_warehouse_creation_form_and_empty_list(client):
    response = client.get("/")

    assert response.status_code == 200
    assert b"Create a warehouse" in response.data
    assert b"No warehouses yet." in response.data


def test_creating_multiple_warehouses_lists_their_details(client):
    client.post("/warehouses", data={"name": "Apples", "capacity": "10"})
    client.post("/warehouses", data={"name": "Oranges", "capacity": "20"})

    response = client.get("/")

    assert b"Apples" in response.data
    assert b"Balance: 0" in response.data
    assert b"Capacity: 10.0" in response.data
    assert b"Oranges" in response.data
    assert b"Capacity: 20.0" in response.data


@pytest.mark.parametrize(
    ("name", "capacity", "error"),
    [
        ("   ", "10", b"Warehouse name cannot be empty."),
        ("Apples", "large", b"Capacity must be a number."),
    ],
)
def test_invalid_warehouse_is_not_created(client, name, capacity, error):
    response = client.post(
        "/warehouses", data={"name": name, "capacity": capacity}
    )

    assert response.status_code == 200
    assert error in response.data
    assert b"No warehouses yet." in response.data


def test_adding_items_never_exceeds_capacity(client):
    client.post("/warehouses", data={"name": "Apples", "capacity": "5"})

    client.post("/warehouses/0", data={"amount": "3", "action": "add"})
    assert b"Balance: 3.0" in client.get("/").data

    client.post("/warehouses/0", data={"amount": "9", "action": "add"})

    response = client.get("/")

    assert b"Balance: 5.0" in response.data


def test_taking_items_never_drops_balance_below_zero(client):
    client.post("/warehouses", data={"name": "Apples", "capacity": "5"})
    client.post("/warehouses/0", data={"amount": "3", "action": "add"})

    client.post("/warehouses/0", data={"amount": "8", "action": "take"})
    response = client.get("/")

    assert b"Balance: 0.0" in response.data


def test_removing_warehouse_removes_only_the_selected_warehouse(client):
    client.post("/warehouses", data={"name": "Apples", "capacity": "5"})
    client.post("/warehouses", data={"name": "Oranges", "capacity": "8"})

    response = client.post("/warehouses/0/delete")

    assert response.status_code == 302
    page = client.get("/")
    assert b"Apples" not in page.data
    assert b"Oranges" in page.data
