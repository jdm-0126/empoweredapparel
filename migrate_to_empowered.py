#!/usr/bin/env python3
"""
Migration script to move from jshoes_db to empowered_db
"""

import sqlite3
import os
from app import create_app
from models import db

def migrate_database():
    app = create_app()
    
    with app.app_context():
        # Check if old database exists
        old_db_files = ['empowered.db', 'instance/empowered.db']
        old_db_path = None
        
        for db_file in old_db_files:
            if os.path.exists(db_file):
                old_db_path = db_file
                break
        
        if old_db_path:
            print(f"Found existing database: {old_db_path}")
            print("Creating new empowered database...")
            
            # Create new database structure
            db.create_all()
            
            # Copy data from old database
            old_conn = sqlite3.connect(old_db_path)
            old_conn.row_factory = sqlite3.Row
            
            # Get current database URI and connect
            if app.config['SQLALCHEMY_DATABASE_URI'].startswith('sqlite:///'):
                new_db_path = app.config['SQLALCHEMY_DATABASE_URI'].replace('sqlite:///', '')
                new_conn = sqlite3.connect(new_db_path)
                
                # Copy tables
                tables_to_copy = ['user', 'product', 'order', 'order_item', 'inquiry', 'admin_settings', 'contact_settings']
                
                for table in tables_to_copy:
                    try:
                        # Get data from old database
                        old_cursor = old_conn.execute(f"SELECT * FROM {table}")
                        rows = old_cursor.fetchall()
                        
                        if rows:
                            # Get column names
                            columns = [description[0] for description in old_cursor.description]
                            placeholders = ','.join(['?' for _ in columns])
                            
                            # Insert into new database
                            new_conn.executemany(
                                f"INSERT OR REPLACE INTO {table} ({','.join(columns)}) VALUES ({placeholders})",
                                [tuple(row) for row in rows]
                            )
                            print(f"Copied {len(rows)} records from {table}")
                    except sqlite3.OperationalError as e:
                        print(f"Table {table} not found or error: {e}")
                
                new_conn.commit()
                new_conn.close()
                
            old_conn.close()
            print("Migration completed successfully!")
        else:
            print("No existing database found. Creating new empowered database...")
            db.create_all()
            print("New database created!")

if __name__ == '__main__':
    migrate_database()