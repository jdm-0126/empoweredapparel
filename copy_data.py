#!/usr/bin/env python3
"""
Copy data from old jshoes database to new empowered database
"""

import sqlite3
import os

def copy_data():
    # Check for old database
    old_db_files = ['jshoes.db', 'instance/jshoes.db']
    old_db_path = None
    
    for db_file in old_db_files:
        if os.path.exists(db_file):
            old_db_path = db_file
            break
    
    if not old_db_path:
        print("No old database found. Starting fresh with empowered.db")
        return
    
    print(f"Found old database: {old_db_path}")
    print("Copying data to empowered.db...")
    
    # Connect to both databases
    old_conn = sqlite3.connect(old_db_path)
    old_conn.row_factory = sqlite3.Row
    new_conn = sqlite3.connect('empowered.db')
    
    # Tables to copy from old database
    tables_to_copy = ['inquiry', 'contact_settings']
    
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
    
    # Copy non-admin users
    try:
        old_cursor = old_conn.execute("SELECT * FROM user WHERE username != 'admin'")
        rows = old_cursor.fetchall()
        
        if rows:
            columns = [description[0] for description in old_cursor.description]
            placeholders = ','.join(['?' for _ in columns])
            
            new_conn.executemany(
                f"INSERT OR REPLACE INTO user ({','.join(columns)}) VALUES ({placeholders})",
                [tuple(row) for row in rows]
            )
            print(f"Copied {len(rows)} non-admin users")
    except sqlite3.OperationalError as e:
        print(f"User table not found or error: {e}")
    
    new_conn.commit()
    new_conn.close()
    old_conn.close()
    
    print("Data migration completed!")

if __name__ == '__main__':
    copy_data()