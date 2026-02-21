import datetime
from typing import List, Dict, Optional


class Habit:
    """
    Represents a habit with a name, description, and periodicity.
    Tracks when the habit was created and all completion timestamps.
    """

    def __init__(self, name: str, description: str, periodicity: str, created_at: Optional[datetime.datetime] = None):
        """
        Initialize a new habit.

        Args:
            name: The name of the habit
            description: A description of what the habit entails
            periodicity: Either 'daily' or 'weekly'
            created_at: When the habit was created (defaults to now)
        """
        self.name = name.strip().lower()
        self.description = description.strip()
        self.periodicity = periodicity.lower()
        self.created_at = created_at if created_at else datetime.datetime.now()
        self.completions: List[datetime.datetime] = []

        if self.periodicity not in ['daily', 'weekly']:
            raise ValueError("Periodicity must be 'daily' or 'weekly'")

    def mark_completed(self, completion_time: Optional[datetime.datetime] = None):
        """
        Mark the habit as completed at a specific time.

        Args:
            completion_time: When the habit was completed (defaults to now)
        """
        time = completion_time if completion_time else datetime.datetime.now()
        self.completions.append(time)
        self.completions.sort()  # Keep completions in chronological order

    def get_current_streak(self) -> int:
        """
        Calculate the current streak of consecutive periods.

        Returns:
            The number of consecutive periods the habit has been maintained
        """
        if not self.completions:
            return 0

        sorted_completions = sorted(self.completions, reverse=True)
        today = datetime.datetime.now()

        # Determine period length in days
        period_days = 1 if self.periodicity == 'daily' else 7

        # Group completions by period
        periods = self._group_by_period(sorted_completions)

        # Check if current period has a completion
        current_period_start = self._get_period_start(today)

        # If no completion in current period, check if last period was completed
        if current_period_start not in periods:
            # Check if we're still within grace period (current period not yet ended)
            last_completion = sorted_completions[0]
            if (today - last_completion).days > period_days:
                return 0

        # Count consecutive periods backwards from today
        streak = 0
        check_date = today

        while True:
            period_start = self._get_period_start(check_date)
            if period_start in periods:
                streak += 1
                # Move to previous period
                check_date = period_start - datetime.timedelta(days=1)
            else:
                break

        return streak

    def get_longest_streak(self) -> int:
        """
        Calculate the longest streak of consecutive periods ever achieved.

        Returns:
            The maximum number of consecutive periods maintained
        """
        if not self.completions:
            return 0

        periods = self._group_by_period(sorted(self.completions))
        period_list = sorted(periods.keys())

        if not period_list:
            return 0

        period_days = 1 if self.periodicity == 'daily' else 7
        max_streak = 1
        current_streak = 1

        for i in range(1, len(period_list)):
            expected_next = period_list[i - 1] + datetime.timedelta(days=period_days)
            actual_next = period_list[i]

            # Check if periods are consecutive
            if abs((actual_next - expected_next).days) <= 1:  # Allow 1 day tolerance
                current_streak += 1
                max_streak = max(max_streak, current_streak)
            else:
                current_streak = 1

        return max_streak

    def _get_period_start(self, dt: datetime.datetime) -> datetime.datetime:
        """
        Get the start of the period for a given datetime.

        Args:
            dt: The datetime to find the period start for

        Returns:
            The start of the period (midnight for daily, Monday for weekly)
        """
        if self.periodicity == 'daily':
            return dt.replace(hour=0, minute=0, second=0, microsecond=0)
        else:  # weekly
            # Get Monday of the week
            days_since_monday = dt.weekday()
            monday = dt - datetime.timedelta(days=days_since_monday)
            return monday.replace(hour=0, minute=0, second=0, microsecond=0)

    def _group_by_period(self, completions: List[datetime.datetime]) -> Dict[
        datetime.datetime, List[datetime.datetime]]:
        """
        Group completions by their period (day or week).

        Args:
            completions: List of completion timestamps

        Returns:
            Dictionary mapping period start to list of completions in that period
        """
        periods = {}
        for completion in completions:
            period_start = self._get_period_start(completion)
            if period_start not in periods:
                periods[period_start] = []
            periods[period_start].append(completion)
        return periods