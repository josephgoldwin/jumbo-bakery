CREATE DATABASE IF NOT EXISTS jumbo_bakery;
USE jumbo_bakery;

CREATE TABLE IF NOT EXISTS products (
    id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    description TEXT,
    price DECIMAL(10, 2) NOT NULL,
    image_url VARCHAR(255)
);

CREATE TABLE IF NOT EXISTS orders (
    id INT AUTO_INCREMENT PRIMARY KEY,
    customer_name VARCHAR(100) NOT NULL,
    customer_email VARCHAR(100),
    order_date DATETIME DEFAULT CURRENT_TIMESTAMP,
    total_amount DECIMAL(10, 2)
);

CREATE TABLE IF NOT EXISTS order_items (
    id INT AUTO_INCREMENT PRIMARY KEY,
    order_id INT,
    product_id INT,
    quantity INT,
    price DECIMAL(10, 2),
    FOREIGN KEY (order_id) REFERENCES orders(id),
    FOREIGN KEY (product_id) REFERENCES products(id)
);

-- Insert dummy data
INSERT INTO products (name, description, price, image_url) VALUES 
('Chocolate Cake', 'Rich dark chocolate cake', 15.00, 'chocolate_cake.jpg'),
('Sourdough Bread', 'Freshly baked sourdough', 5.00, 'sourdough.jpg'),
('Croissant', 'Buttery french croissant', 3.50, 'croissant.jpg');
