DROP TABLE IF EXISTS ligne_order CASCADE; 
DROP TABLE IF EXISTS orders CASCADE;
DROP TABLE IF EXISTS product_sub_category CASCADE;
DROP TABLE IF EXISTS client CASCADE;
DROP TABLE IF EXISTS product CASCADE;
DROP TABLE IF EXISTS sub_category CASCADE;
DROP TABLE IF EXISTS city CASCADE;
DROP TABLE IF EXISTS state CASCADE;
DROP TABLE IF EXISTS category CASCADE;
DROP TABLE IF EXISTS region CASCADE;
DROP TABLE IF EXISTS ship_mode CASCADE;
DROP TABLE IF EXISTS segment CASCADE;

CREATE TABLE segment (
    segment VARCHAR(50) PRIMARY KEY
);

CREATE TABLE ship_mode (
    ship_mode VARCHAR(50) PRIMARY KEY
);

CREATE TABLE region (
    region VARCHAR(50) PRIMARY KEY
);

CREATE TABLE category (
    category VARCHAR(50) PRIMARY KEY
);

CREATE TABLE state (
    state VARCHAR(50) PRIMARY KEY,
    country VARCHAR(50),
    region VARCHAR(50),
    FOREIGN KEY (region) REFERENCES region(region)
);

CREATE TABLE city (
    city VARCHAR(100),
    state VARCHAR(50),
    PRIMARY KEY (city, state),
    FOREIGN KEY (state) REFERENCES state(state)
);

CREATE TABLE sub_category (
    sub_category VARCHAR(50) PRIMARY KEY,
    category VARCHAR(50),
    FOREIGN KEY (category) REFERENCES category(category)
);

CREATE TABLE product (
    product_id VARCHAR(50),
    product_name TEXT,
    PRIMARY KEY (product_id, product_name)
);

CREATE TABLE product_sub_category (
    product_id VARCHAR(50),
    sub_category VARCHAR(50),
    product_name TEXT,
    date_ajout TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    PRIMARY KEY (product_id, product_name, sub_category),
    FOREIGN KEY (product_id, product_name) REFERENCES product(product_id, product_name),
    FOREIGN KEY (sub_category) REFERENCES sub_category(sub_category)
);

CREATE TABLE client (
    customer_id VARCHAR(50) PRIMARY KEY,
    customer_name VARCHAR(150),
    segment VARCHAR(50),
    city VARCHAR(100),
    state VARCHAR(50),
    postal_code VARCHAR(20),
    FOREIGN KEY (segment) REFERENCES segment(segment),
    FOREIGN KEY (city, state) REFERENCES city(city, state)
);

CREATE TABLE orders (
    order_id VARCHAR(50) PRIMARY KEY,
    customer_id VARCHAR(50),
    ship_mode VARCHAR(50),
    order_date DATE,
    ship_date DATE,
    FOREIGN KEY (customer_id) REFERENCES client(customer_id),
    FOREIGN KEY (ship_mode) REFERENCES ship_mode(ship_mode)
);

-- ✅ VERSION CORRIGÉE AVEC ROW ID (clé primaire)
CREATE TABLE ligne_order (
    row_id INTEGER PRIMARY KEY,
    order_id VARCHAR(50),
    product_id VARCHAR(50),
    product_name TEXT,
    quantity INTEGER,
    sales NUMERIC(10, 4),
    discount NUMERIC(10, 4),
    profit NUMERIC(10, 4),
    FOREIGN KEY (product_id, product_name) REFERENCES product(product_id, product_name)
);
