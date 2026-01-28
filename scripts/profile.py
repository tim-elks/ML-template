"""Profiling utilities for performance analysis."""

import cProfile
import io
import pstats
import time
from functools import wraps
from typing import Any, Callable, TypeVar

F = TypeVar("F", bound=Callable[..., Any])


def profile(func: F) -> F:
    """Decorator to profile a function's performance.

    Args:
        func: Function to profile.

    Returns:
        Wrapped function that prints profiling stats after execution.

    Example:
        >>> @profile
        ... def compute_intensive_task():
        ...     result = sum(i**2 for i in range(10000))
        ...     return result
    """

    @wraps(func)
    def wrapper(*args: Any, **kwargs: Any) -> Any:
        profiler = cProfile.Profile()
        profiler.enable()

        result = func(*args, **kwargs)

        profiler.disable()

        # Print stats
        s = io.StringIO()
        ps = pstats.Stats(profiler, stream=s).sort_stats("cumulative")
        ps.print_stats(20)  # Top 20 functions
        print(s.getvalue())

        return result

    return wrapper  # type: ignore


def time_function(func: F) -> F:
    """Simple timing decorator.

    Args:
        func: Function to time.

    Returns:
        Wrapped function that prints execution time.

    Example:
        >>> @time_function
        ... def slow_task():
        ...     time.sleep(1)
    """

    @wraps(func)
    def wrapper(*args: Any, **kwargs: Any) -> Any:
        start = time.perf_counter()
        result = func(*args, **kwargs)
        end = time.perf_counter()
        print(f"{func.__name__} took {end - start:.4f} seconds")
        return result

    return wrapper  # type: ignore


def profile_to_file(output_file: str = "profile.prof") -> Callable[[F], F]:
    """Decorator to save profiling results to a file.

    Args:
        output_file: Path to save profiling results.

    Returns:
        Decorator function.

    Example:
        >>> @profile_to_file("my_profile.prof")
        ... def my_function():
        ...     pass
        >>> # View with: python -m pstats my_profile.prof
    """

    def decorator(func: F) -> F:
        @wraps(func)
        def wrapper(*args: Any, **kwargs: Any) -> Any:
            profiler = cProfile.Profile()
            profiler.enable()

            result = func(*args, **kwargs)

            profiler.disable()
            profiler.dump_stats(output_file)
            print(f"Profile saved to {output_file}")
            print(f"View with: python -m pstats {output_file}")

            return result

        return wrapper  # type: ignore

    return decorator


if __name__ == "__main__":
    # Example usage
    @profile
    def example_function() -> int:
        """Example function to demonstrate profiling."""
        total = 0
        for i in range(100000):
            total += i**2
        return total

    @time_function
    def another_example() -> list[int]:
        """Another example function."""
        return [i**2 for i in range(50000)]

    print("Running profiled function...")
    result1 = example_function()
    print(f"Result: {result1}\n")

    print("Running timed function...")
    result2 = another_example()
    print(f"Result length: {len(result2)}")
