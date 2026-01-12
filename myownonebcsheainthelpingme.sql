CREATE TABLE orders (
    order_no TEXT PRIMARY KEY,
    purch_amt REAL,
    order_date TEXT
);

INSERT INTO orders (order_no, purch_amt, order_date) VALUES
    ('70001', 150.5, '2023-01-10'),
    ('70002', 250.0, '2023-01-15'),
    ('70003', 300.75, '2023-01-20'),
    ('70004', 400.0, '2023-01-25'),
    ('70005', 500.25, '2023-01-30');

SELECT * FROM orders;
