#!/usr/bin/env python
import argparse
import logging
import signal
import sys
import src.setup as setup
import src.models as models
import src.build_models as build_models
log = logging.getLogger('app')
verbose_log_format = '%(levelname)s:%(name)s:%(filename)s:%(lineno)d:~ %(message)s'
normal_log_format = '%(levelname)s:%(name)s:~ %(message)s'

def main():
    choices = ['setup', 'models', 'build-models']
    parser = argparse.ArgumentParser(description='Data Challenge')
    parser.add_argument('--step',
                        choices=choices,
                        default = 'build-models',
                        help='Which data step challenge to run')

    parser.add_argument('--skip-previous',
                       action='store_true',
                       help='Include all previous steps before the selected step')

    parser.add_argument('--log-level',
                       choices=['DEBUG', 'INFO', 'WARNING', 'ERROR', 'CRITICAL'],
                       default='INFO',
                       help='The log level to use')

    parser.add_argument('-v', '--verbose',
                       action='store_true',
                       default=False,
                       help='Adds file/line details to log messages')

    args = parser.parse_args()
    logging.basicConfig(
        level=args.log_level,
        format=verbose_log_format if args.verbose else normal_log_format
    )

    step_index = choices.index(args.step)
    steps = choices[(step_index if args.skip_previous else 0):(step_index + 1)]
    log.info(f'Running steps: {steps}')

    for step in steps:
        match step:
            case 'setup':
                setup.run()
            case 'models':
                models.run()
            case 'build-models':
                build_models.run()

def signal_handler(signum, _):
    log.debug(f'Received signal {signum} to terminate')
    log.info('Exiting...')
    exit(0)

if __name__ == '__main__':
    signal.signal(signal.SIGINT, signal_handler)
    signal.signal(signal.SIGTERM, signal_handler)
    sys.exit(main())
