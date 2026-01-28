"""Main entry point for the ML template application."""

import sys
from pathlib import Path

from loguru import logger

from ml_template.config import load_config, setup_directories


def setup_logging(log_level: str = "INFO") -> None:
    """Setup logging configuration.

    Args:
        log_level: Logging level (DEBUG, INFO, WARNING, ERROR, CRITICAL).
    """
    logger.remove()  # Remove default handler
    logger.add(
        sys.stderr,
        format="<green>{time:YYYY-MM-DD HH:mm:ss}</green> | <level>{level: <8}</level> | <cyan>{name}</cyan>:<cyan>{function}</cyan>:<cyan>{line}</cyan> - <level>{message}</level>",
        level=log_level,
        colorize=True,
    )

    # Create logs directory
    Path("logs").mkdir(exist_ok=True)
    logger.add(
        "logs/app_{time:YYYY-MM-DD}.log",
        rotation="00:00",
        retention="30 days",
        level=log_level,
        format="{time:YYYY-MM-DD HH:mm:ss} | {level: <8} | {name}:{function}:{line} - {message}",
    )


def main() -> int:
    """Main application entry point.

    Returns:
        Exit code (0 for success, non-zero for failure).
    """
    try:
        # Load configuration
        config = load_config()

        # Setup logging
        setup_logging(config.log_level)
        logger.info(f"Starting {config.app_name} in {config.app_env} environment")

        # Setup directories
        setup_directories(config)
        logger.info("Directories setup completed")

        # Add your application logic here
        logger.info("Application running successfully")

        return 0

    except Exception as e:
        logger.exception(f"Application failed: {e}")
        return 1


if __name__ == "__main__":
    sys.exit(main())
