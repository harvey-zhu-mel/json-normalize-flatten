import logging
from utilities import config


def create_logger():
    logging.basicConfig(filename=config.LOG_FILENAME,
                        level=getattr(logging, config.LOG_LEVEL),
                        format=config.LOG_FORMAT)
