-- create DATABASE IF NOT EXISTS college;
-- USE college;
-- DROP TABLE IF EXISTS students;

-- CREATE TABLE students (
--     id INT AUTO_INCREMENT PRIMARY KEY,
--     name VARCHAR(50),
--     major VARCHAR(50)
-- ); 
-- INSERT INTO students (name, major)
-- VALUES ('Jane Smith', 'Electrical Engineering'),
-- ('Bruce Wayne', 'Business Administration'),
-- ('Clark Kent', 'Journalism');
-- USE college;
-- SELECT * FROM students;

CREATE DATABASE auth_db;
USE auth_db;

CREATE TABLE users (
    id INT AUTO_INCREMENT PRIMARY KEY,
    username VARCHAR(50) NOT NULL UNIQUE,
    password VARCHAR(255) NOT NULL
);

-- Insert a test user (In production, passwords MUST be hashed!)
INSERT INTO users (username, password) VALUES ('testuser', 'password123');