import asyncio
import logging
import sqlite3
from sqlite3 import Error

# Configure logging
logging.basicConfig(level=logging.INFO)

# Database connection function
async def create_connection(db_file):
    conn = None
    try:
        conn = sqlite3.connect(db_file)
        logging.info("Connected to database")
    except Error as e:
        logging.error(f"Error connecting to database: {e}")
    return conn

# Function to optimize database with indexes and foreign keys
async def optimize_database(conn):
    try:
        sql_create_table = '''CREATE TABLE IF NOT EXISTS user (
            id INTEGER PRIMARY KEY,
            name TEXT NOT NULL
        );'''  
        sql_create_orders_table = '''CREATE TABLE IF NOT EXISTS orders (
            order_id INTEGER PRIMARY KEY,
            user_id INTEGER,
            product TEXT NOT NULL,
            FOREIGN KEY (user_id) REFERENCES user (id)
        );'''  

        cursor = conn.cursor()
        cursor.execute(sql_create_table)
        cursor.execute(sql_create_orders_table)
        conn.commit()

        # Create an index on the user table for optimization
        cursor.execute("CREATE INDEX IF NOT EXISTS idx_user_name ON user (name);")
        logging.info("Database optimized with indexes and foreign keys")
    except Error as e:
        logging.error(f"Error optimizing database: {e}")

# Sample async function for a heavy task
async def heavy_task():
    logging.info("Starting heavy task...")
    await asyncio.sleep(5)  # Simulate a heavy task
    logging.info("Heavy task completed")

async def main():
    database = "pythonsqlite.db"
    conn = await create_connection(database)
    if conn:
        await optimize_database(conn)
        await heavy_task()
        conn.close()

if __name__ == '__main__':
    asyncio.run(main())
