from contextlib import closing
from csv import reader as csv_reader
from time import perf_counter
import logging

from src.common import *

log = logging.getLogger('app.setup')
batch_size = 10000

def run():
    log.debug('running db setup')
    # make sure we have a clean database
    purge_database()
    # load the raw model
    stmts = run_queries_from_file('src/raw.sql')
    tables = get_table_names(stmts)
    log.info(f'created tables: {tables}')

    with closing(get_connection()) as conn:
        conn.execute('BEGIN')
        process_file(conn, batch_size)
        conn.commit()


def process_file(conn, batch_size: int):
    start = perf_counter()
    batch_count = 0
    records = 0
    file = 'resources/data.csv'

    log.debug(f'processing raw file `{file}`')
    with open(file, 'r') as file:
        batch = []
        reader = csv_reader(file)

        # skip header row
        next(reader)

        for row in reader:
            batch.append(row)
            if len(batch) >= batch_size:
                batch_count += 1
                records += len(batch)
                process_batch(conn, batch)
                if batch_count % 50 == 0:
                    log.debug(f'processed {batch_count} batches containing {records} records')
                batch = []

        if batch:
            batch_count += 1
            records += len(batch)
            process_batch(conn, batch)

    process_time = perf_counter() - start
    log.info(f'processed {batch_count} batches containing {records} records in {process_time:.2f} seconds')

def process_batch(conn, batch):
    with closing(conn.cursor()) as cursor:
        # retry the batch until it succeeds or we give up
        for attempt in range(0, 11):
            try:
                cursor.executemany('INSERT INTO raw (voter_id, county, candidate) VALUES (?, ?, ?)', batch)
            except Exception as e:
                if attempt >= 10:
                    raise e
                pass
            finally:
                break
