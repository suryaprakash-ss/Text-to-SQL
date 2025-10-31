# mcp_server/db.py 

import psycopg2
import psycopg2.extras

def get_connection():
    return psycopg2.connect(
        dbname="postgres",
        user="postgres",
        password="3162513",
        host="localhost",
        port="5432"
    )

def execute_query(query):
    conn = get_connection()
    cur = conn.cursor(cursor_factory=psycopg2.extras.RealDictCursor)

    try:
        cur.execute(query)

        try:
            rows = cur.fetchall()
            headers = [desc.name for desc in cur.description]
        except psycopg2.ProgrammingError:
            # No rows returned (e.g., UPDATE/CREATE/ALTER)
            rows = []
            headers = []

        conn.commit()  # <--- THIS IS CRUCIAL
        return {"headers": headers, "rows": rows}

    except Exception as e:
        conn.rollback()
        return {"error": str(e)}

    finally:
        cur.close()
        conn.close()