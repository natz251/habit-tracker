import datetime
from tracker import HabitTracker


def setup_predefined_habits(tracker: HabitTracker):
    """
    Set up 5 predefined habits with 4 weeks of example data.
    Includes at least one daily and one weekly habit.
    """
    today = datetime.datetime.now()

    # Create 5 predefined habits
    exercise = tracker.add_habit("exercise", "30 minutes of physical activity", "daily")
    reading = tracker.add_habit("reading", "Read for 30 minutes", "weekly")
    meditation = tracker.add_habit("meditation", "10 minutes of mindfulness", "daily")
    meal_prep = tracker.add_habit("meal prep", "Prepare meals for the week", "weekly")
    journaling = tracker.add_habit("journaling", "Write in journal", "daily")

    # Exercise: Completed every day for 28 days (4 weeks), perfect streak
    for i in range(28):
        exercise.mark_completed(today - datetime.timedelta(days=i))

    # Reading: Completed once per week for 4 weeks, perfect streak
    for week in range(4):
        # Complete on different days each week for variety
        reading.mark_completed(today - datetime.timedelta(weeks=week, days=2))

    # Meditation: Completed most days but missed a few (23 out of 28 days)
    missed_days = {3, 8, 12, 20, 25}  # Days when meditation was missed
    for i in range(28):
        if i not in missed_days:
            meditation.mark_completed(today - datetime.timedelta(days=i))

    # Meal Prep: Completed 3 out of 4 weeks (missed week 2)
    for week in [0, 2, 3]:  # Missed week 1
        meal_prep.mark_completed(today - datetime.timedelta(weeks=week, days=0))

    # Journaling: Strong start, then fell off (only 14 days)
    for i in range(14):
        journaling.mark_completed(today - datetime.timedelta(days=i))