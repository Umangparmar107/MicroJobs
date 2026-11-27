-- MicroJobs database schema
-- Reconstructed from the SQL queries in app.py

CREATE DATABASE IF NOT EXISTS micro_jobs_db;
USE micro_jobs_db;

CREATE TABLE IF NOT EXISTS users (
    user_id       INT AUTO_INCREMENT PRIMARY KEY,
    name          VARCHAR(100) NOT NULL,
    email         VARCHAR(255) NOT NULL UNIQUE,
    password_hash VARCHAR(255) NOT NULL,
    role          ENUM('student', 'client') NOT NULL,  -- student = Job Worker, client = Job Creator
    created_at    TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE IF NOT EXISTS jobs (
    job_id      INT AUTO_INCREMENT PRIMARY KEY,
    client_id   INT NOT NULL,
    title       VARCHAR(200) NOT NULL,
    description TEXT NOT NULL,
    budget      INT NOT NULL,                          -- in rupees
    category    VARCHAR(100),
    deadline    DATE,
    created_at  TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (client_id) REFERENCES users (user_id)
);
