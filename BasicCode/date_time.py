"""
Date and time utilities for displaying current date and time in EST timezone.

Provides:
- DateTimeEST.print_date_time() -> None  # Prints current date and time in EST
- DateTimeEST.get_date_time() -> str  # Returns current date and time in EST as a string

This module is safe to import and call from other code. Running it as a script demonstrates usage.
"""

from datetime import datetime
import pytz


class DateTimeEST:
    """Class for displaying date and time in EST timezone."""

    @staticmethod
    def print_date_time() -> None:
        """Print the current date and time in EST timezone."""
        est = pytz.timezone('US/Eastern')
        current_time = datetime.now(est)
        formatted_time = current_time.strftime("%Y-%m-%d %H:%M:%S %Z")
        print(f"Current Date and Time (EST): {formatted_time}")

    @staticmethod
    def get_date_time() -> str:
        """Return the current date and time in EST timezone as a formatted string."""
        est = pytz.timezone('US/Eastern')
        current_time = datetime.now(est)
        formatted_time = current_time.strftime("%Y-%m-%d %H:%M:%S %Z")
        return formatted_time


if __name__ == "__main__":
    dt = DateTimeEST()
    dt.print_date_time()
    print(f"Also: {dt.get_date_time()}")
