import datetime
import pytest
from habit import Habit
from tracker import HabitTracker
from analytics import Analytics


@pytest.fixture
def daily_habit():
    """A fresh daily habit with no completions."""
    return Habit("exercise", "30 minutes of physical activity", "daily")


@pytest.fixture
def weekly_habit():
    """A fresh weekly habit with no completions."""
    return Habit("reading", "Read for 30 minutes", "weekly")


@pytest.fixture
def tracker():
    """A fresh HabitTracker with no habits."""
    return HabitTracker()


@pytest.fixture
def populated_tracker():
    """A HabitTracker preloaded with several habits and completions."""
    t = HabitTracker()
    today = datetime.datetime.now()

    exercise = t.add_habit("exercise", "Daily workout", "daily")
    for i in range(7):
        exercise.mark_completed(today - datetime.timedelta(days=i))

    reading = t.add_habit("reading", "Weekly reading", "weekly")
    for week in range(3):
        reading.mark_completed(today - datetime.timedelta(weeks=week, days=2))

    meditation = t.add_habit("meditation", "Mindfulness", "daily")
    # Missed day 3 — breaks the streak
    for i in [0, 1, 2, 4, 5, 6]:
        meditation.mark_completed(today - datetime.timedelta(days=i))

    journaling = t.add_habit("journaling", "Write in journal", "daily")
    # Only completed 14 days ago — no active streak
    journaling.mark_completed(today - datetime.timedelta(days=14))

    return t


# ================================================================
# HABIT CREATION TESTS
# ================================================================

class TestHabitCreation:

    def test_create_daily_habit(self):
        habit = Habit("exercise", "Daily workout", "daily")
        assert habit.name == "exercise"
        assert habit.description == "Daily workout"
        assert habit.periodicity == "daily"

    def test_create_weekly_habit(self):
        habit = Habit("reading", "Weekly reading", "weekly")
        assert habit.periodicity == "weekly"

    def test_name_is_lowercased_and_stripped(self):
        habit = Habit("  Exercise  ", "desc", "daily")
        assert habit.name == "exercise"

    def test_description_is_stripped(self):
        habit = Habit("exercise", "  Daily workout  ", "daily")
        assert habit.description == "Daily workout"

    def test_periodicity_is_lowercased(self):
        habit = Habit("exercise", "desc", "DAILY")
        assert habit.periodicity == "daily"

    def test_invalid_periodicity_raises_error(self):
        with pytest.raises(ValueError):
            Habit("exercise", "desc", "monthly")

    def test_empty_periodicity_raises_error(self):
        with pytest.raises(ValueError):
            Habit("exercise", "desc", "")

    def test_created_at_defaults_to_now(self):
        before = datetime.datetime.now()
        habit = Habit("exercise", "desc", "daily")
        after = datetime.datetime.now()
        assert before <= habit.created_at <= after

    def test_created_at_can_be_set_explicitly(self):
        custom_time = datetime.datetime(2024, 1, 1, 10, 0, 0)
        habit = Habit("exercise", "desc", "daily", created_at=custom_time)
        assert habit.created_at == custom_time

    def test_new_habit_has_no_completions(self, daily_habit):
        assert daily_habit.completions == []


# ================================================================
# HABIT COMPLETION TESTS
# ================================================================

class TestHabitCompletion:

    def test_mark_completed_adds_entry(self, daily_habit):
        daily_habit.mark_completed()
        assert len(daily_habit.completions) == 1

    def test_mark_completed_with_custom_time(self, daily_habit):
        custom_time = datetime.datetime(2024, 6, 15, 9, 0, 0)
        daily_habit.mark_completed(custom_time)
        assert daily_habit.completions[0] == custom_time

    def test_multiple_completions_are_sorted(self, daily_habit):
        today = datetime.datetime.now()
        daily_habit.mark_completed(today - datetime.timedelta(days=2))
        daily_habit.mark_completed(today)
        daily_habit.mark_completed(today - datetime.timedelta(days=1))
        assert daily_habit.completions == sorted(daily_habit.completions)

    def test_completion_defaults_to_now(self, daily_habit):
        before = datetime.datetime.now()
        daily_habit.mark_completed()
        after = datetime.datetime.now()
        assert before <= daily_habit.completions[0] <= after


# ================================================================
# STREAK TESTS — DAILY
# ================================================================

class TestDailyStreak:

    def test_no_completions_returns_zero(self, daily_habit):
        assert daily_habit.get_current_streak() == 0

    def test_single_completion_today_returns_one(self, daily_habit):
        daily_habit.mark_completed(datetime.datetime.now())
        assert daily_habit.get_current_streak() == 1

    def test_consecutive_days_streak(self, daily_habit):
        today = datetime.datetime.now()
        for i in range(5):
            daily_habit.mark_completed(today - datetime.timedelta(days=i))
        assert daily_habit.get_current_streak() == 5

    def test_streak_breaks_after_missed_day(self, daily_habit):
        today = datetime.datetime.now()
        daily_habit.mark_completed(today)
        daily_habit.mark_completed(today - datetime.timedelta(days=1))
        # Gap: day 2 is missed
        daily_habit.mark_completed(today - datetime.timedelta(days=3))
        assert daily_habit.get_current_streak() == 2

    def test_old_completion_gives_zero_streak(self, daily_habit):
        daily_habit.mark_completed(datetime.datetime.now() - datetime.timedelta(days=14))
        assert daily_habit.get_current_streak() == 0

    def test_longest_streak_tracks_historical_best(self, daily_habit):
        today = datetime.datetime.now()
        # 5-day streak 2 weeks ago
        for i in range(10, 15):
            daily_habit.mark_completed(today - datetime.timedelta(days=i))
        # Current 2-day streak
        for i in range(0, 2):
            daily_habit.mark_completed(today - datetime.timedelta(days=i))
        assert daily_habit.get_longest_streak() == 5

    def test_longest_streak_equals_current_when_unbroken(self, daily_habit):
        today = datetime.datetime.now()
        for i in range(7):
            daily_habit.mark_completed(today - datetime.timedelta(days=i))
        assert daily_habit.get_longest_streak() == daily_habit.get_current_streak()

    def test_no_completions_longest_streak_is_zero(self, daily_habit):
        assert daily_habit.get_longest_streak() == 0


# ================================================================
# STREAK TESTS — WEEKLY
# ================================================================

class TestWeeklyStreak:

    def test_weekly_single_completion_streak_is_one(self, weekly_habit):
        weekly_habit.mark_completed(datetime.datetime.now())
        assert weekly_habit.get_current_streak() == 1

    def test_weekly_consecutive_weeks_streak(self, weekly_habit):
        today = datetime.datetime.now()
        for week in range(4):
            weekly_habit.mark_completed(today - datetime.timedelta(weeks=week, days=2))
        assert weekly_habit.get_current_streak() == 4

    def test_weekly_streak_breaks_after_missed_week(self, weekly_habit):
        today = datetime.datetime.now()
        weekly_habit.mark_completed(today)
        # Skip week 1
        weekly_habit.mark_completed(today - datetime.timedelta(weeks=2))
        assert weekly_habit.get_current_streak() == 1

    def test_weekly_longest_streak(self, weekly_habit):
        today = datetime.datetime.now()
        for week in range(4):
            weekly_habit.mark_completed(today - datetime.timedelta(weeks=week))
        assert weekly_habit.get_longest_streak() == 4


# ================================================================
# HABIT TRACKER TESTS
# ================================================================

class TestHabitTracker:

    def test_add_habit(self, tracker):
        habit = tracker.add_habit("exercise", "desc", "daily")
        assert habit is not None
        assert len(tracker.habits) == 1

    def test_add_multiple_habits(self, tracker):
        tracker.add_habit("exercise", "desc", "daily")
        tracker.add_habit("reading", "desc", "weekly")
        assert len(tracker.habits) == 2

    def test_get_habit_by_name(self, tracker):
        tracker.add_habit("exercise", "desc", "daily")
        habit = tracker.get_habit("exercise")
        assert habit is not None
        assert habit.name == "exercise"

    def test_get_habit_case_insensitive(self, tracker):
        tracker.add_habit("exercise", "desc", "daily")
        habit = tracker.get_habit("EXERCISE")
        assert habit is not None

    def test_get_habit_not_found_returns_none(self, tracker):
        result = tracker.get_habit("nonexistent")
        assert result is None

    def test_delete_habit(self, tracker):
        tracker.add_habit("exercise", "desc", "daily")
        result = tracker.delete_habit("exercise")
        assert result is True
        assert len(tracker.habits) == 0

    def test_delete_habit_not_found_returns_false(self, tracker):
        result = tracker.delete_habit("nonexistent")
        assert result is False

    def test_delete_habit_does_not_affect_others(self, tracker):
        tracker.add_habit("exercise", "desc", "daily")
        tracker.add_habit("reading", "desc", "weekly")
        tracker.delete_habit("exercise")
        assert tracker.get_habit("reading") is not None
        assert len(tracker.habits) == 1

    def test_complete_habit(self, tracker):
        tracker.add_habit("exercise", "desc", "daily")
        result = tracker.complete_habit("exercise")
        assert result is True
        habit = tracker.get_habit("exercise")
        assert len(habit.completions) == 1

    def test_complete_habit_not_found_returns_false(self, tracker):
        result = tracker.complete_habit("nonexistent")
        assert result is False

    def test_complete_habit_with_custom_time(self, tracker):
        tracker.add_habit("exercise", "desc", "daily")
        custom_time = datetime.datetime(2024, 3, 10, 8, 0, 0)
        tracker.complete_habit("exercise", custom_time)
        habit = tracker.get_habit("exercise")
        assert habit.completions[0] == custom_time

    def test_list_habits_returns_copy(self, tracker):
        tracker.add_habit("exercise", "desc", "daily")
        listed = tracker.list_habits()
        listed.clear()
        assert len(tracker.habits) == 1

    def test_empty_tracker_list_habits(self, tracker):
        assert tracker.list_habits() == []


# ================================================================
# ANALYTICS TESTS
# ================================================================

class TestAnalytics:

    def test_get_all_habits_returns_all(self, populated_tracker):
        habits = Analytics.get_all_habits(populated_tracker.habits)
        assert len(habits) == 4

    def test_get_all_habits_empty(self):
        assert Analytics.get_all_habits([]) == []

    def test_get_habits_by_periodicity_daily(self, populated_tracker):
        daily = Analytics.get_habits_by_periodicity(populated_tracker.habits, "daily")
        assert all(h.periodicity == "daily" for h in daily)
        assert len(daily) == 3  # exercise, meditation, journaling

    def test_get_habits_by_periodicity_weekly(self, populated_tracker):
        weekly = Analytics.get_habits_by_periodicity(populated_tracker.habits, "weekly")
        assert all(h.periodicity == "weekly" for h in weekly)
        assert len(weekly) == 1  # reading

    def test_get_habits_by_periodicity_case_insensitive(self, populated_tracker):
        daily = Analytics.get_habits_by_periodicity(populated_tracker.habits, "DAILY")
        assert len(daily) == 3

    def test_get_habits_by_periodicity_no_match(self, populated_tracker):
        result = Analytics.get_habits_by_periodicity(populated_tracker.habits, "monthly")
        assert result == []

    def test_get_longest_streak_all(self, populated_tracker):
        longest = Analytics.get_longest_streak_all(populated_tracker.habits)
        assert longest == 7  # exercise has a 7-day streak

    def test_get_longest_streak_all_empty(self):
        assert Analytics.get_longest_streak_all([]) == 0

    def test_get_longest_streak_for_habit(self, populated_tracker):
        longest = Analytics.get_longest_streak_for_habit(populated_tracker.habits, "exercise")
        assert longest == 7

    def test_get_longest_streak_for_habit_not_found(self, populated_tracker):
        result = Analytics.get_longest_streak_for_habit(populated_tracker.habits, "nonexistent")
        assert result == 0

    def test_get_longest_streak_for_habit_case_insensitive(self, populated_tracker):
        result = Analytics.get_longest_streak_for_habit(populated_tracker.habits, "EXERCISE")
        assert result == 7

    def test_get_habit_summary_structure(self, populated_tracker):
        summary = Analytics.get_habit_summary(populated_tracker.habits)
        assert len(summary) == 4
        for item in summary:
            assert "name" in item
            assert "description" in item
            assert "periodicity" in item
            assert "current_streak" in item
            assert "longest_streak" in item
            assert "total_completions" in item
            assert "created_at" in item

    def test_get_habit_summary_values(self, populated_tracker):
        summary = Analytics.get_habit_summary(populated_tracker.habits)
        exercise_data = next(h for h in summary if h["name"] == "exercise")
        assert exercise_data["total_completions"] == 7
        assert exercise_data["periodicity"] == "daily"

    def test_get_habit_summary_empty(self):
        assert Analytics.get_habit_summary([]) == []

    def test_get_struggling_habits_default_threshold(self, populated_tracker):
        struggling = Analytics.get_struggling_habits(populated_tracker.habits)
        # journaling only completed 14 days ago — current streak is 0
        names = [h.name for h in struggling]
        assert "journaling" in names

    def test_get_struggling_habits_custom_threshold(self, populated_tracker):
        # threshold=8 means exercise (streak=7) should also be struggling
        struggling = Analytics.get_struggling_habits(populated_tracker.habits, threshold=8)
        names = [h.name for h in struggling]
        assert "exercise" in names

    def test_get_struggling_habits_none_struggling(self):
        tracker = HabitTracker()
        today = datetime.datetime.now()
        h = tracker.add_habit("exercise", "desc", "daily")
        for i in range(5):
            h.mark_completed(today - datetime.timedelta(days=i))
        struggling = Analytics.get_struggling_habits(tracker.habits, threshold=2)
        assert struggling == []

    def test_get_struggling_habits_empty_list(self):
        assert Analytics.get_struggling_habits([]) == []