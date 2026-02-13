import psycopg2
from config.database import DATABASE_URI

def get_db_connection():
    """
    Establishes a connection to the database.
    
    Returns:
        psycopg2.extensions.connection: Database connection object.
    
    Raises:
        Exception: If an error occurs while connecting to the database.
    """
    try:
        connect_str = DATABASE_URI
        connection = psycopg2.connect(connect_str)
        return connection
    except psycopg2.Error as e:
        logger.error(f"Failed to connect to the database: {e}")
        raise

# Example usage in main.py
if __name__ == "__main__":
    conn = get_db_connection()
    if conn:
        logger.info("Successfully connected to the database")
        conn.close()