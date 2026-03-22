import os
from dotenv import load_dotenv
import psycopg2

from .exceptions import DatabaseConnectionError

load_dotenv()

def get_db_config():
    return {
        "host": os.getenv("DB_HOST"),
        "port": os.getenv("DB_PORT"),
        "dbname": os.getenv("DB_NAME"),
        "user": os.getenv("DB_USER"),
        "password": os.getenv("DB_PASSWORD"),
    }

def get_connection():
    try:
        return psycopg2.connect(**get_db_config())
    except psycopg2.Error as error:
        raise DatabaseConnectionError(
            "No fue posible establecer la conexión con PostgreSQL."
        ) from error
