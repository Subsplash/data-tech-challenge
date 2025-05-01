import re
from src.common import get_table_names, sql_blob_to_stmts


def test_models(cursor):
    with open('sql/models.sql', 'r') as f:
        sql = f.read()
        stmts = sql_blob_to_stmts(sql)
        tables = set(get_table_names(stmts))

        actual_tables = []
        res = cursor.execute('SELECT name FROM sqlite_master WHERE type = "table";')
        for row in res.fetchall():
            actual_tables.append(row['name'])

        missing_tables = tables - set(actual_tables)
        assert missing_tables == set(), f'Missing tables: {missing_tables}'
