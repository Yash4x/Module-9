-- ==========================================
-- SQL Assignment: FastAPI + PostgreSQL
-- ==========================================

-- (A) CREATE TABLES
-- ==========================================

-- Create users table
CREATE TABLE users (
    id SERIAL PRIMARY KEY,
    username VARCHAR(50) NOT NULL UNIQUE,
    email VARCHAR(100) NOT NULL UNIQUE,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Create calculations table with foreign key to users
CREATE TABLE calculations (
    id SERIAL PRIMARY KEY,
    operation VARCHAR(20) NOT NULL,
    operand_a FLOAT NOT NULL,
    operand_b FLOAT NOT NULL,
    result FLOAT NOT NULL,
    timestamp TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    user_id INTEGER NOT NULL,
    FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE
);

-- ==========================================
-- (B) INSERT RECORDS
-- ==========================================

-- Insert users
INSERT INTO users (username, email) 
VALUES 
('alice', 'alice@example.com'), 
('bob', 'bob@example.com');

-- Insert calculations
INSERT INTO calculations (operation, operand_a, operand_b, result, user_id)
VALUES
('add', 2, 3, 5, 1),
('divide', 10, 2, 5, 1),
('multiply', 4, 5, 20, 2);

-- ==========================================
-- (C) QUERY DATA
-- ==========================================

-- Retrieve all users
SELECT * FROM users;

-- Retrieve all calculations
SELECT * FROM calculations;

-- Join users and calculations to show username with calculation details
SELECT u.username, c.operation, c.operand_a, c.operand_b, c.result
FROM calculations c
JOIN users u ON c.user_id = u.id;

-- Bonus: Get calculations with timestamps and user info
SELECT 
    u.username, 
    u.email,
    c.operation, 
    c.operand_a, 
    c.operand_b, 
    c.result,
    c.timestamp
FROM calculations c
JOIN users u ON c.user_id = u.id
ORDER BY c.timestamp DESC;

-- ==========================================
-- (D) UPDATE A RECORD
-- ==========================================

-- Update the result of calculation with id = 1
UPDATE calculations
SET result = 6
WHERE id = 1;

-- Verify the update
SELECT * FROM calculations WHERE id = 1;

-- ==========================================
-- (E) DELETE A RECORD
-- ==========================================

-- Delete calculation with id = 2
DELETE FROM calculations
WHERE id = 2;

-- Verify the deletion
SELECT * FROM calculations;

-- ==========================================
-- BONUS QUERIES (Optional)
-- ==========================================

-- Count calculations per user
SELECT u.username, COUNT(c.id) as calculation_count
FROM users u
LEFT JOIN calculations c ON u.id = c.user_id
GROUP BY u.username;

-- Get all multiplication operations
SELECT * FROM calculations WHERE operation = 'multiply';

-- Find calculations with results greater than 10
SELECT u.username, c.operation, c.result
FROM calculations c
JOIN users u ON c.user_id = u.id
WHERE c.result > 10;
