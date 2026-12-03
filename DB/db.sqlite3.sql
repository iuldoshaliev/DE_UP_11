BEGIN TRANSACTION;

CREATE TABLE IF NOT EXISTS manufacturers (
    manufacturer_id INTEGER NOT NULL,
    manufacturer_name TEXT,
    PRIMARY KEY(manufacturer_id)
);

CREATE TABLE IF NOT EXISTS categories (
    category_id INTEGER NOT NULL,
    category_name TEXT,
    PRIMARY KEY(category_id)
);

CREATE TABLE IF NOT EXISTS subcategories (
    subcategory_id INTEGER NOT NULL,
    category_id INTEGER,
    subcategory_name TEXT,
    PRIMARY KEY(subcategory_id),
    FOREIGN KEY(category_id) REFERENCES categories(category_id)
);

CREATE TABLE IF NOT EXISTS variants (
    variant_id INTEGER NOT NULL,
    execution TEXT,
    PRIMARY KEY(variant_id)
);

CREATE TABLE IF NOT EXISTS products (
    product_id INTEGER NOT NULL,
    article TEXT,
    category_id INTEGER,
    subcategory_id INTEGER,
    image TEXT,
    product_name TEXT,
    manufacturer_id INTEGER,
    description TEXT,
    material TEXT,
    base_price REAL,
    PRIMARY KEY(product_id),
    FOREIGN KEY(category_id) REFERENCES categories(category_id),
    FOREIGN KEY(subcategory_id) REFERENCES subcategories(subcategory_id),
    FOREIGN KEY(manufacturer_id) REFERENCES manufacturers(manufacturer_id)
);

CREATE TABLE IF NOT EXISTS stock_items (
    stock_item_id INTEGER NOT NULL,
    product_id INTEGER,
    variant_id INTEGER,
    available_quantity INTEGER,
    PRIMARY KEY(stock_item_id),
    FOREIGN KEY(product_id) REFERENCES products(product_id),
    FOREIGN KEY(variant_id) REFERENCES variants(variant_id)
);

CREATE TABLE IF NOT EXISTS roles (
    role_id INTEGER NOT NULL,
    role_name TEXT,
    PRIMARY KEY(role_id)
);

CREATE TABLE IF NOT EXISTS users (
    user_id INTEGER NOT NULL,
    last_name TEXT,
    first_name TEXT,
    middle_name TEXT,
    login TEXT,
    role_id INTEGER,
    PRIMARY KEY(user_id),
    FOREIGN KEY(role_id) REFERENCES roles(role_id)
);

CREATE TABLE IF NOT EXISTS orders (
    order_id INTEGER NOT NULL,
    order_number INTEGER,
    order_date TEXT,
    user_id INTEGER,
    PRIMARY KEY(order_id),
    FOREIGN KEY(user_id) REFERENCES users(user_id)
);

CREATE TABLE IF NOT EXISTS order_items (
    order_item_id INTEGER NOT NULL,
    order_id INTEGER,
    stock_item_id INTEGER,
    quantity INTEGER,
    unit_price REAL,
    PRIMARY KEY(order_item_id),
    FOREIGN KEY(order_id) REFERENCES orders(order_id),
    FOREIGN KEY(stock_item_id) REFERENCES stock_items(stock_item_id)
);

COMMIT;