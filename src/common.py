import logging
import re
from contextlib import closing
from sqlite3 import connect, Connection, Row


log = logging.getLogger('app.common')
DB_PATH = 'resources/db.sqlite'



# def get_connection() -> Connection:
#     '''Get a connection to the SQLite database.
#        The context manager will not implicitly close the connection.

#        Consider doing the following or you will need to manually close the connection:
#        with contextlib.closing(get_connection()) as conn:
#     Returns:
#         Connection: A SQLite connection object configured with:
#             - WAL journal mode
#             - 30 second timeout
#             - No thread checking
#             - Autocommit mode (isolation_level=None)
#     '''
#     conn = connect(DB_PATH, check_same_thread=False, isolation_level=None, timeout=30)
#     conn.row_factory = Row
#     with closing(conn.cursor()) as cursor:
#         cursor.execute('PRAGMA journal_mode=WAL')
#     conn.commit()
#     return conn

def get_connection() -> Connection:
    '''Get a connection to the SQLite database optimized for bulk inserts.

       Consider doing the following or you will need to manually close the connection:
       with contextlib.closing(get_connection()) as conn:
    Returns:
        Connection: A SQLite connection object configured with:
            - 30 second timeout
            - No thread checking
            - Autocommit mode (isolation_level=None)
    '''
    conn = connect(DB_PATH, check_same_thread=False, isolation_level=None, timeout=30)
    conn.row_factory = Row
    conn.execute('PRAGMA journal_mode = OFF;')
    conn.execute('PRAGMA synchronous = 0;')
    conn.execute('PRAGMA cache_size = 1000000;')  # give it 1 GB
    conn.execute('PRAGMA locking_mode = EXCLUSIVE;')
    conn.execute('PRAGMA temp_store = MEMORY;')
    return conn

def purge_database():
    '''Wipes the database'''
    log.debug('purging database')
    with closing(get_connection()) as conn:
        with closing(conn.cursor()) as cursor:
            cursor.execute('PRAGMA writable_schema = 1;')
            cursor.execute('DELETE FROM sqlite_master;')
            cursor.execute('PRAGMA writable_schema = 0;')
            cursor.execute('VACUUM;')
            cursor.execute('PRAGMA integrity_check;')
        conn.commit()

def run_queries(sql: str, return_results: bool = False) -> list[str]:
    '''Splits the SQL into statements and executes them.
    '''
    stmts = sql_blob_to_stmts(sql)
    results = []
    with closing(get_connection()) as conn:
        with closing(conn.cursor()) as cursor:
            for stmt in stmts:
                log.debug(f'running statement: `{stmt}`')
                count = cursor.execute(stmt).rowcount
                if return_results:
                    results.append({'count': count, 'stmt': stmt})
        conn.commit()

    if return_results:
        return results
    else:
        return stmts

def sql_blob_to_stmts(sql: str) -> list[str]:
    lines = []
    # remove sql comments
    for line in sql.splitlines():
        if not line.strip().startswith('--'):
            lines.append(line)

    sql_lines = '\n'.join(lines)

    # split into statements
    cleaned_stmts = [stmt.strip() for stmt in sql_lines.split(';')]
    # remove empty statements
    filtered_stmts = list(filter(None, cleaned_stmts))
    # add semicolons
    return [f'{stmt};' for stmt in filtered_stmts]

def run_queries_from_file(file: str, return_results: bool = False) -> list[str]:
    '''Runs the SQL statements in the file.
    '''
    log.debug(f'running queries from file: `{file}`')
    with open(file, 'r') as f:
        sql = f.read()
        return run_queries(sql, return_results)

def get_table_names(stmts: list[str]) -> list[str]:
    '''Returns a list of table names from create queries.
    '''
    tables = []
    for stmt in stmts:
        m = re.search(r'create\s+table\s+(.+)\(', stmt, re.I)
        if m != None:
            tables.append(m.group(1).strip())
    tables.sort()
    return tables
