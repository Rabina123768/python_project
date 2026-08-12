import mysql.connector

def dbConnection():
    conn = None
    try:
        conn = mysql.connector.connect(
            host="localhost",
            user="root",
            password="",
            database="db_python_bank"
        )
        cursor = conn.cursor(buffered=True)
        cursor.execute("SELECT DATABASE();")
        cursor.close()
        return conn
    except mysql.connector.Error as err:
        print(f"Failed to connect: {err}")
        return None
