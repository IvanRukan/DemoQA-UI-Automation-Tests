import logging
import os
from framework.config.config_manager import ConfigManager


def setup_logging():
    log_config = ConfigManager.get_instance().get_logging_config()
    log_level = getattr(logging, log_config.level.upper())
    log_format = log_config.format
    log_file = log_config.file

    os.makedirs(os.path.dirname(log_file), exist_ok=True)

    logging.basicConfig(
        level=log_level,
        format=log_format,
        handlers=[
            logging.FileHandler(log_file, encoding='utf-8'),
            logging.StreamHandler()
        ]
    )

setup_logging()
