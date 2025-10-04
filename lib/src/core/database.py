import sqlite3
import os

# Use absolute path to database file
DATABASE_FILE = os.path.join(os.path.dirname(__file__), "../../../trading.db")

def get_db_connection():
    conn = sqlite3.connect(DATABASE_FILE)
    conn.row_factory = sqlite3.Row
    return conn

def create_tables():
    conn = get_db_connection()
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS strategies (
            id TEXT PRIMARY KEY,
            name TEXT NOT NULL,
            description TEXT,
            code TEXT NOT NULL
        )
    """)

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS backtests (
            id TEXT PRIMARY KEY,
            strategy_id TEXT NOT NULL,
            start_time TEXT NOT NULL,
            end_time TEXT NOT NULL,
            total_pl REAL,
            win_loss_ratio REAL,
            sharpe_ratio REAL,
            max_drawdown REAL,
            average_trade_duration REAL,
            FOREIGN KEY (strategy_id) REFERENCES strategies (id)
        )
    """)

    conn.commit()
    conn.close()

if __name__ == "__main__":
    create_tables()
