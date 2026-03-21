import importlib
import os

from .exceptions import DatabaseConnectionError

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
        psycopg2 = importlib.import_module("psycopg2")
    except ModuleNotFoundError as error:
        raise DatabaseConnectionError(
            "psycopg2 no está instalado. Instala la dependencia para usar PostgreSQL."
        ) from error

    try:
        return psycopg2.connect(**get_db_config())
    except psycopg2.Error as error:
        raise DatabaseConnectionError(
            "No fue posible establecer la conexión con PostgreSQL."
        ) from error
