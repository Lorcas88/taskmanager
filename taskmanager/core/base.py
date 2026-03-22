from psycopg2.extras import RealDictCursor
from .db import get_connection

def row_to_dict(cursor, row):
    columns = [column[0] for column in cursor.description]
    return dict(zip(columns, row))


def rows_to_dicts(cursor, rows):
    columns = [column[0] for column in cursor.description]
    return [dict(zip(columns, row)) for row in rows]


def execute_query(query, values=None, fetchone=False, fetchall=False, commit=False):
    connection = get_connection()
    # cursor = connection.cursor()
    cursor = connection.cursor(cursor_factory=RealDictCursor)
    try:
        cursor.execute(query, values or ())
        
        if commit:
            connection.commit()

        if fetchone:
            row = cursor.fetchone()
            return row

        if fetchall:
            rows = cursor.fetchall()
            return rows

        return []
    finally:
        cursor.close()
        connection.close()


def get_all(query, values=None):
    return execute_query(query, values=values, fetchall=True)


def get_id(query, record_id):
    return execute_query(query, values=(record_id,), fetchone=True)


def create(query, values):
    return execute_query(query, values=values, fetchone=True, commit=True)


def update(query, values):
    return execute_query(query, values=values, fetchone=True, commit=True)


def delete(query, record_id):
    return execute_query(query, values=(record_id,), fetchone=True, commit=True)