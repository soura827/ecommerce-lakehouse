
from ingestion.csv_extraction import extract_csv


def test_products_csv():
    records = extract_csv("products.csv")

    assert len(records) > 0
    assert "product_id" in records[0]
    assert "product_name" in records[0]


def test_orders_csv():
    records = extract_csv("orders.csv")

    assert len(records) > 0
    assert "order_id" in records[0]
    assert "customer_id" in records[0]
