import logging
from src.common import *

log = logging.getLogger('app.models')

def run():
    log.debug('adding models to db')
    stmts = run_queries_from_file('sql/models.sql')
    tables = get_table_names(stmts)
    log.info(f'created tables: {tables}')
