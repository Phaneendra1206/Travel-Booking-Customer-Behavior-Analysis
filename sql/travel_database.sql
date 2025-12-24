CREATE DATABASE travel;
USE travel;

CREATE TABLE customers (
    customer_id INT PRIMARY KEY AUTO_INCREMENT,
    name VARCHAR(100),
    email VARCHAR(100),
    phone VARCHAR(15)
);

CREATE TABLE packages (
    package_id INT PRIMARY KEY AUTO_INCREMENT,
    destination VARCHAR(100),
    price DECIMAL(10,2),
    duration_days INT
);

CREATE TABLE seasons (
    season_id INT PRIMARY KEY AUTO_INCREMENT,
    name VARCHAR(50)
);

CREATE TABLE bookings (
    booking_id INT PRIMARY KEY AUTO_INCREMENT,
    customer_id INT,
    package_id INT,
    season_id INT,
    booking_date DATE,
    travel_start_date DATE,
    num_people INT,
    status VARCHAR(20),
    FOREIGN KEY (customer_id) REFERENCES customers(customer_id),
    FOREIGN KEY (package_id) REFERENCES packages(package_id),
    FOREIGN KEY (season_id) REFERENCES seasons(season_id)
);

CREATE TABLE feedback (
    feedback_id INT PRIMARY KEY AUTO_INCREMENT,
    booking_id INT,
    rating INT,
    comment TEXT,
    FOREIGN KEY (booking_id) REFERENCES bookings(booking_id)
);
