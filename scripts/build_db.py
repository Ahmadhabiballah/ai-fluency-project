from datetime import date, timedelta
from pathlib import Path
import random
import sqlite3


ROOT = Path(__file__).resolve().parents[1]
DB_PATH = ROOT / "data" / "store.db"
SEED = 20261227


def build_customers():
    names = [
        "Noa Cohen",
        "Omer Levi",
        "Maya Ben-David",
        "Yoni Mizrahi",
        "Rina Peretz",
        "David Azulay",
        "Maryam Hassan",
        "Maryam Hassan",
        "Lior Shalev",
        "Tamar Katz",
        "Avi Biton",
        "Dana Bar",
        "Eli Ronen",
        "Shira Malka",
        "Gilad Ohayon",
        "Neta Shapira",
        "Amit Dayan",
        "Yael Golan",
        "Roi Dahan",
        "Michal Erez",
        "Itai Naveh",
        "Sivan Mor",
        "Nir Koren",
        "Hila Ben-Ami",
        "Asaf Hadad",
        "Orly Sasson",
        "Yosef Turgeman",
        "Moran Alon",
        "Keren Vaknin",
        "Barak Amir",
        "Adi Shani",
        "Ronit Harari",
        "Erez Azulay",
        "Tal Nissim",
        "Einav Shalom",
        "Moshe Vaknin",
        "Lena Baruch",
        "Shani Ozeri",
        "Yaniv Arad",
        "Miri Elbaz",
    ]
    city_values = [
        "Haifa",
        "haifa",
        "HAIFA",
        "Tel Aviv",
        "tel aviv",
        "TEL AVIV",
        "Jerusalem",
        "jerusalem",
        "JERUSALEM",
        "Beer Sheva",
        "Rishon LeZion",
        "Netanya",
        "Ashdod",
        "Herzliya",
        "Kfar Saba",
    ]
    customers = []
    for cust_id, name in enumerate(names, start=1):
        if cust_id in {19, 34}:
            city = None
        else:
            city = city_values[(cust_id - 1) % len(city_values)]
        customers.append((cust_id, name, city))
    return customers


def build_products():
    return [
        (1, "The Midnight Library", "Fiction", 18.99),
        (2, "Educated", "Memoir", 16.50),
        (3, "Atomic Habits", "Self-Help", 21.00),
        (4, "The Pragmatic Programmer", "Technology", 34.95),
        (5, "Sapiens", "History", 24.75),
        (6, "The Hobbit", "Fantasy", 14.99),
        (7, "The Alchemist", "Fiction", 13.50),
        (8, "Clean Code", "Technology", 32.00),
        (9, "Becoming", "Memoir", 19.95),
        (10, "Thinking, Fast and Slow", "Psychology", 22.50),
        (11, "Dune", "Science Fiction", 17.99),
        (12, "The Little Prince", "Children", 9.99),
        (13, "The Body Keeps the Score", "Psychology", 26.00),
        (14, "The Book Thief", "Historical Fiction", 15.75),
        (15, "Designing Data-Intensive Applications", "Technology", 39.99),
    ]


PRODUCT_COSTS = {
    1: 9.50,
    2: 8.25,
    3: 13.50,
    4: 19.50,
    5: 11.00,
    6: 6.50,
    7: 5.25,
    8: 21.50,
    9: 12.75,
    10: 12.00,
    11: 8.00,
    12: 4.00,
    13: 14.50,
    14: 7.50,
    15: 29.00,
}


def build_orders(rng, customers):
    start = date(2024, 1, 1)
    end = date(2025, 12, 31)
    date_span = (end - start).days
    orders = []
    for order_id in range(1, 151):
        cust_id = rng.choice(customers)[0]
        order_date = start + timedelta(days=rng.randint(0, date_span))
        status = "cancelled" if 3 <= order_id <= 32 else rng.choice(["delivered", "shipped"])
        orders.append((order_id, cust_id, order_date.isoformat(), status))
    orders[0] = (1, 7, orders[0][2], "delivered")
    orders[1] = (2, 8, orders[1][2], "shipped")
    return orders


def build_order_items(rng, orders, products):
    current_prices = {product_id: price for product_id, _, _, price in products}
    historical_prices = {
        1: 16.99,
        4: 29.95,
        6: 12.99,
        8: 27.50,
        15: 34.99,
    }
    cutoff = date(2025, 4, 1)
    items = []
    for order_id, _, order_date_text, _ in orders:
        order_date = date.fromisoformat(order_date_text)
        item_count = rng.randint(1, 3)
        product_ids = rng.sample(list(current_prices), item_count)
        for product_id in product_ids:
            unit_price = current_prices[product_id]
            if order_date < cutoff and product_id in historical_prices:
                unit_price = historical_prices[product_id]
            qty = rng.randint(1, 3)
            items.append((order_id, product_id, qty, unit_price))
    return items


def create_database():
    rng = random.Random(SEED)
    customers = build_customers()
    products = build_products()
    orders = build_orders(rng, customers)
    order_items = build_order_items(rng, orders, products)
    products_with_cost = [
        (*product, PRODUCT_COSTS[product[0]])
        for product in products
    ]

    customers = [
        (cust_id, name, city + " " if cust_id in {16, 20, 22} else city)
        for cust_id, name, city in customers
    ]
    orders = [
        (
            order_id,
            cust_id,
            (
                f"{order_date[8:10]}/{order_date[5:7]}/{order_date[:4]}"
                if order_id % 10 == 7
                else order_date
            ),
            status,
        )
        for order_id, cust_id, order_date, status in orders
    ]
    order_items = [
        (
            order_id,
            product_id,
            qty,
            round(unit_price * 100) if order_id % 12 == 6 else unit_price,
        )
        for order_id, product_id, qty, unit_price in order_items
    ]

    DB_PATH.parent.mkdir(parents=True, exist_ok=True)
    if DB_PATH.exists():
        DB_PATH.unlink()

    with sqlite3.connect(DB_PATH) as connection:
        connection.execute("PRAGMA foreign_keys = ON")
        connection.executescript(
            """
            CREATE TABLE customers (
                cust_id INTEGER PRIMARY KEY,
                name TEXT NOT NULL,
                city TEXT
            );

            CREATE TABLE products (
                product_id INTEGER PRIMARY KEY,
                name TEXT NOT NULL,
                category TEXT NOT NULL,
                price REAL NOT NULL,
                cost REAL NOT NULL
            );

            CREATE TABLE orders (
                order_id INTEGER PRIMARY KEY,
                cust_id INTEGER NOT NULL,
                ord_dt TEXT NOT NULL,
                status TEXT NOT NULL,
                FOREIGN KEY (cust_id) REFERENCES customers (cust_id)
            );

            CREATE TABLE order_items (
                order_id INTEGER NOT NULL,
                product_id INTEGER NOT NULL,
                qty INTEGER NOT NULL,
                unit_price REAL NOT NULL,
                PRIMARY KEY (order_id, product_id),
                FOREIGN KEY (order_id) REFERENCES orders (order_id),
                FOREIGN KEY (product_id) REFERENCES products (product_id)
            );
            """
        )
        connection.executemany(
            "INSERT INTO customers (cust_id, name, city) VALUES (?, ?, ?)",
            customers,
        )
        connection.executemany(
            "INSERT INTO products (product_id, name, category, price, cost) VALUES (?, ?, ?, ?, ?)",
            products_with_cost,
        )
        connection.executemany(
            "INSERT INTO orders (order_id, cust_id, ord_dt, status) VALUES (?, ?, ?, ?)",
            orders,
        )
        connection.executemany(
            "INSERT INTO order_items (order_id, product_id, qty, unit_price) VALUES (?, ?, ?, ?)",
            order_items,
        )
        connection.commit()

        for table in ("customers", "products", "orders", "order_items"):
            count = connection.execute(
                f"SELECT COUNT(*) FROM {table}"
            ).fetchone()[0]
            print(f"{table}: {count}")


if __name__ == "__main__":
    create_database()
