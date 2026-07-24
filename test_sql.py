"""
Test script to execute and validate all SQL scripts against SQLite database.
"""

import os
import sqlite3

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DB_PATH = os.path.join(BASE_DIR, "data", "processed", "gastric_cancer_commercial.db")
SQL_DIR = os.path.join(BASE_DIR, "sql")


def execute_sql_files():
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    # Execute views
    views_file = os.path.join(SQL_DIR, "02_create_views.sql")
    with open(views_file, "r") as f:
        views_sql = f.read()
    cursor.executescript(views_sql)
    print("[SQL TEST] Created analytical views successfully.")

    # Execute queries
    queries_file = os.path.join(SQL_DIR, "03_kpi_analytical_queries.sql")
    with open(queries_file, "r") as f:
        queries_sql = f.read()

    # Split queries by semicolon
    statements = [s.strip() for s in queries_sql.split(";") if s.strip() and not s.strip().startswith("--")]
    print(f"[SQL TEST] Executing business KPI queries...")

    for idx, stmt in enumerate(statements, 1):
        if not stmt:
            continue
        try:
            res = cursor.execute(stmt).fetchall()
            print(f"  Query {idx} executed cleanly -> {len(res)} rows returned.")
        except Exception as e:
            print(f"  [ERROR] Query {idx} failed: {e}")

    conn.close()


if __name__ == "__main__":
    execute_sql_files()
