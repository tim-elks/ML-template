"""Helper utility functions."""

import json
import time
from functools import wraps
from pathlib import Path
from typing import Any, Callable, TypeVar, Union

from loguru import logger

F = TypeVar("F", bound=Callable[..., Any])


def timer(func: F) -> F:
    """Decorator to measure function execution time.

    Args:
        func: Function to be timed.

    Returns:
        Wrapped function that logs execution time.

    Example:
        >>> @timer
        ... def slow_function():
        ...     time.sleep(1)
        >>> slow_function()
    """

    @wraps(func)
    def wrapper(*args: Any, **kwargs: Any) -> Any:
        start_time = time.time()
        result = func(*args, **kwargs)
        end_time = time.time()
        elapsed = end_time - start_time
        logger.info(f"{func.__name__} took {elapsed:.4f} seconds")
        return result

    return wrapper  # type: ignore


def load_json(path: Union[Path, str]) -> dict[str, Any]:
    """Load JSON data from file.

    Args:
        path: Path to JSON file.

    Returns:
        Parsed JSON data.

    Raises:
        FileNotFoundError: If file doesn't exist.
        json.JSONDecodeError: If file contains invalid JSON.

    Example:
        >>> data = load_json("config.json")
    """
    path = Path(path)
    if not path.exists():
        raise FileNotFoundError(f"File not found: {path}")

    with open(path) as f:
        data: dict[str, Any] = json.load(f)
        return data


def save_json(data: dict[str, Any], path: Union[Path, str], indent: int = 2) -> None:
    """Save data to JSON file.

    Args:
        data: Data to save.
        path: Path to save JSON file.
        indent: JSON indentation level.

    Example:
        >>> save_json({"key": "value"}, "output.json")
    """
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)

    with open(path, "w") as f:
        json.dump(data, f, indent=indent)

    logger.info(f"Saved JSON to {path}")


def ensure_dir(path: Union[Path, str]) -> Path:
    """Ensure directory exists, create if it doesn't.

    Args:
        path: Directory path.

    Returns:
        Path object to the directory.

    Example:
        >>> dir_path = ensure_dir("data/processed")
    """
    path = Path(path)
    path.mkdir(parents=True, exist_ok=True)
    return path


def retry(max_attempts: int = 3, delay: float = 1.0) -> Callable[[F], F]:
    """Decorator to retry a function on failure.

    Args:
        max_attempts: Maximum number of retry attempts.
        delay: Delay between retries in seconds.

    Returns:
        Decorator function.

    Example:
        >>> @retry(max_attempts=3, delay=2.0)
        ... def flaky_function():
        ...     # Function that might fail
        ...     pass
    """

    def decorator(func: F) -> F:
        @wraps(func)
        def wrapper(*args: Any, **kwargs: Any) -> Any:
            for attempt in range(1, max_attempts + 1):
                try:
                    return func(*args, **kwargs)
                except Exception as e:
                    if attempt == max_attempts:
                        logger.error(f"{func.__name__} failed after {max_attempts} attempts")
                        raise
                    logger.warning(
                        f"{func.__name__} failed (attempt {attempt}/{max_attempts}): {e}"
                    )
                    time.sleep(delay)

        return wrapper  # type: ignore

    return decorator
