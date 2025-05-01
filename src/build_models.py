import logging
from src.common import  run_queries_from_file
log = logging.getLogger('app.analyze')

file = 'sql/build_models.sql'
def run():
    log.debug('building models')
    stmts = run_queries_from_file(file, return_results=True)

    for idx, result in enumerate(stmts):
      if log.isEnabledFor(logging.DEBUG):
          log.info(f'{result["count"]} records affected by query `{result["stmt"]}`')
      else:
          log.info(f'{result["count"]} records affected by query #{idx} in `{file}`')
