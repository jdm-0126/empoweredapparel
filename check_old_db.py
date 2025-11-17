#!/usr/bin/env python3
"""
Check structure of old database
"""

import sqlite3
import os

def check_old_database():
    old_db_files = ['jshoes.db', 'instance/jshoes.db']
    
    for db_file in old_db_files:
        if os.path.exists(db_file):
            print(f"Checking {db_file}:")
            conn = sqlite3.connect(db_file)
            cursor = conn.cursor()
            
            # Get all tables
            cursor.execute("SELECT name FROM sqlite_master WHERE type='table';")
            tables = cursor.fetchall()
            
            print(f"Tables found: {[table[0] for table in tables]}")
            
            # Check each table structure
            for table in tables:
                table_name = table[0]
                cursor.execute(f"PRAGMA table_info({table_name})")
                columns = cursor.fetchall()
                print(f"\n{table_name} columns:")
                for col in columns:
                    print(f"  {col[1]} {col[2]}")
            
            conn.close()
            break

if __name__ == '__main__':
    check_old_database()