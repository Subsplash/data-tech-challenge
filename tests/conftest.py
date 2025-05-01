import pytest
from src.common import get_connection

@pytest.fixture(scope='package')
def conn():
    connection = get_connection()
    yield connection
    connection.close()

@pytest.fixture(scope='package')
def cursor(conn):
    cursor = conn.cursor()
    yield cursor
    cursor.close()

@pytest.fixture(scope='package')
def validate_count_from_sql_file(cursor):
    def validate(file_path, expected):
        with open(file_path, 'r') as f:
            sql = f.read()
        cursor.execute(sql)
        row = cursor.fetchone()
        assert row[0] == expected
    return validate

@pytest.fixture(scope='package')
def validate_dict_from_sql_file(cursor):
    def validate(file_path, expected: dict, type: str):
        with open(file_path, 'r') as f:
            sql = f.read()
        cursor.execute(sql)
        rows = cursor.fetchall()
        for row in rows:
            assert row[1] == expected[row[0]], f'expected {row[0]} {type} to have {expected[row[0]]} votes'
    return validate
