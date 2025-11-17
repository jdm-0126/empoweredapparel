#!/usr/bin/env python3
"""
Simple database creation script for Empowered
"""

import sqlite3
import os
from werkzeug.security import generate_password_hash

def create_empowered_database():
    # Create empowered.db
    db_path = 'empowered.db'
    
    if os.path.exists(db_path):
        print(f"Database {db_path} already exists. Removing...")
        os.remove(db_path)
    
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()
    
    # Create tables
    print("Creating tables...")
    
    # User table
    cursor.execute('''
        CREATE TABLE user (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username VARCHAR(80) UNIQUE NOT NULL,
            email VARCHAR(120) UNIQUE NOT NULL,
            password_hash VARCHAR(128) NOT NULL,
            is_admin BOOLEAN DEFAULT 0,
            is_viewer BOOLEAN DEFAULT 0,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    ''')
    
    # Product table
    cursor.execute('''
        CREATE TABLE product (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name VARCHAR(100) NOT NULL,
            brand VARCHAR(50),
            description TEXT,
            price DECIMAL(10,2) NOT NULL,
            stock INTEGER DEFAULT 0,
            category VARCHAR(50),
            image_url VARCHAR(200),
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    ''')
    
    # Order table
    cursor.execute('''
        CREATE TABLE "order" (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER NOT NULL,
            total_amount DECIMAL(10,2) NOT NULL,
            status VARCHAR(20) DEFAULT 'pending',
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            delivery_date DATE,
            FOREIGN KEY (user_id) REFERENCES user (id)
        )
    ''')
    
    # Order item table
    cursor.execute('''
        CREATE TABLE order_item (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            order_id INTEGER NOT NULL,
            product_id INTEGER NOT NULL,
            quantity INTEGER NOT NULL,
            price DECIMAL(10,2) NOT NULL,
            FOREIGN KEY (order_id) REFERENCES "order" (id),
            FOREIGN KEY (product_id) REFERENCES product (id)
        )
    ''')
    
    # Inquiry table
    cursor.execute('''
        CREATE TABLE inquiry (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name VARCHAR(100) NOT NULL,
            email VARCHAR(120) NOT NULL,
            subject VARCHAR(200) NOT NULL,
            message TEXT NOT NULL,
            status VARCHAR(20) DEFAULT 'new',
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            is_read BOOLEAN DEFAULT 0
        )
    ''')
    
    # Contact settings table
    cursor.execute('''
        CREATE TABLE contact_settings (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            phone VARCHAR(20) DEFAULT '+63 123 456 7890',
            email VARCHAR(120) DEFAULT 'info@empowered.com',
            address TEXT DEFAULT '123 Shoe Street, Manila, Philippines',
            business_hours VARCHAR(100) DEFAULT 'Mon-Sat: 9AM-6PM, Sun: 10AM-4PM',
            facebook_url VARCHAR(200) DEFAULT 'https://www.facebook.com/profile.php?id=61564021213335',
            instagram_url VARCHAR(200) DEFAULT 'https://www.instagram.com/empowered_ph/',
            testimonial1_text TEXT DEFAULT 'Great quality shoes and excellent customer service!',
            testimonial1_author VARCHAR(100) DEFAULT 'Maria Santos',
            testimonial2_text TEXT DEFAULT 'Fast delivery and amazing products. Highly recommended!',
            testimonial2_author VARCHAR(100) DEFAULT 'John Dela Cruz',
            testimonial3_text TEXT DEFAULT 'Best shoe store in town. Will definitely buy again!',
            testimonial3_author VARCHAR(100) DEFAULT 'Ana Rodriguez'
        )
    ''')
    
    # Admin settings table
    cursor.execute('''
        CREATE TABLE admin_settings (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            key VARCHAR(50) UNIQUE NOT NULL,
            value TEXT,
            description TEXT
        )
    ''')
    
    # Insert admin user
    print("Creating admin user...")
    password_hash = generate_password_hash('admin123')
    cursor.execute('''
        INSERT INTO user (username, email, password_hash, is_admin)
        VALUES (?, ?, ?, ?)
    ''', ('admin', 'admin@empowered.com', password_hash, 1))
    
    # Insert default contact settings
    cursor.execute('''
        INSERT INTO contact_settings DEFAULT VALUES
    ''')
    
    # Insert default admin settings
    admin_settings = [
        ('site_name', 'Empowered Store', 'Website name'),
        ('site_email', 'admin@empowered.com', 'Contact email'),
        ('currency', 'USD', 'Default currency'),
        ('tax_rate', '0.08', 'Tax rate (decimal)')
    ]
    
    for key, value, desc in admin_settings:
        cursor.execute('''
            INSERT INTO admin_settings (key, value, description)
            VALUES (?, ?, ?)
        ''', (key, value, desc))
    
    conn.commit()
    conn.close()
    
    print(f"Database {db_path} created successfully!")
    print("Admin credentials: username='admin', password='admin123'")

if __name__ == '__main__':
    create_empowered_database()