# logging.py
import logging
import os
import sys
from logging.handlers import TimedRotatingFileHandler
import structlog

# Directory to store logs
LOG_DIR = os.getenv("LOG_DIR", "logs")
os.makedirs(LOG_DIR, exist_ok=True)

# Base log file name
LOG_FILE = os.path.join(LOG_DIR, "app.log")

def setup_logging(log_level: str = "INFO") -> structlog.BoundLogger:
    """
    Setup single log file with daily rotation.

    Args:
        log_level (str): Logging level as string (DEBUG, INFO, WARNING, ERROR)

    Returns:
        structlog.BoundLogger: Configured logger instance
    """

    # Convert string log_level to logging constant
    log_level = getattr(logging, log_level.upper(), logging.INFO)

    # Daily rotating file handler, keep 30 days of logs
    file_handler = TimedRotatingFileHandler(
        LOG_FILE,
        when="midnight",      # rotate at midnight
        interval=1,
        backupCount=30,       # keep last 30 days
        encoding="utf-8",
        utc=False             # local time
    )
    file_handler.setLevel(logging.DEBUG)  # log all levels to file

    # Console handler
    console_handler = logging.StreamHandler(sys.stdout)
    console_handler.setLevel(log_level)

    # Standard logging configuration
    logging.basicConfig(
        level=logging.DEBUG,      # capture all logs
        format="%(message)s",
        handlers=[file_handler, console_handler],
        force=True,               # reconfigure if called multiple times
    )

    # Structlog configuration
    structlog.configure(
        processors=[
            structlog.contextvars.merge_contextvars,
            structlog.processors.TimeStamper(fmt="iso"),
            structlog.processors.add_log_level,
            structlog.processors.StackInfoRenderer(),
            structlog.processors.format_exc_info,
            structlog.processors.JSONRenderer(),
        ],
        logger_factory=structlog.stdlib.LoggerFactory(),
        cache_logger_on_first_use=True,
    )

    return structlog.get_logger("main")  # single logger for entire app



