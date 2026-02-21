**📋Habit Tracker**

A command-line habit tracking application built with Python. Track daily and weekly habits, monitor streaks, and gain insights through built-in analytics — all persisted locally with SQLite.

**📁Project Structure**
 
**habit_tracker**

    main.py                # Entry point and CLI menu
    habit.py               # Habit data model and streak logic
    tracker.py             # HabitTracker — manages habit collection
    storage.py             # SQLite persistence layer
    analytics.py           # Functional analytics and reporting
    sample_data.py         # Predefined habits with 4 weeks of example data
    test_habit_tracker.py  # Full unit test suite (50 tests)
    requirements.txt       # Project dependencies
    .gitignore             # Excludes __pycache__, habits.db, venv, etc.
    README.md

 **⚙️Environment Setup**

**Prerequisites**

1. Python 3.8 or higher
2. pip (comes bundled with Python)

**1. Clone the Repository**

    git clone https://github.com/your-username/habit-tracker.git
    cd habit-tracker

**2. Create a Virtual Environment**

    python -m venv venv

**Activate it:**

Platform & Command
1. macOS / Linux - source venv/bin/activate
2. Windows (CMD) - venv\Scripts\activate.bat
3. Windows (PowerShell)- venv\Scripts\Activate.ps1

You should see (venv) appear in your terminal prompt.

**3. Install Dependencies**

    pip install -r requirements.txt

**Note:** This project uses only Python standard library modules (sqlite3, datetime). The requirements.txt is included for future extensibility and to document the Python version requirement.

**▶️Running the Application**

    python main.py

On first launch, the app automatically loads 5 predefined habits with 4 weeks of sample data so you can explore all features immediately.

Main Menu
==================================================
HABIT TRACKER MENU
==================================================
1. Create New Habit
2. Complete Habit
3. View All Habits
4. Analyze Habits
5. Delete Habit
6. Exit


**Menu Options**
1. **Create New Habit** - Add a new daily or weekly habit with a name and description 
2. **Complete Habit** - Mark a habit as done for today
3. **View All Habits** - List all habits with current streak, longest streak, and total completions
4. **Analyze Habits** - Access the analytics submenu (see below)
5. **Delete Habit** - Permanently remove a habit and its history
6. **Exit** - Save all data and quit

**Analytics Submenu**

1. View All Habits Summary
2. View Habits by Periodicity (daily / weekly)
3. Get Longest Streak — across all habits
4. Get Longest Streak — for a specific habit
5. View Struggling Habits (streak below threshold)

**🧪Running Tests**

**Install pytest**

    pip install pytest

**Run All Tests**

    pytest

**Run with Verbose Output**

    pytest -v

**Run a Specific Test File**

    pytest tests/test_habit.py
    pytest tests/test_analytics.py

**Example Test Structure**

    test
    test_habit.py -  # Tests for streak calculation,mark_completed 
    test_tracker.py - # Tests for add, delete, complete habit
    test_storage.py -  # Tests for save/load from SQLite
    test_analytics.py - # Tests for filtering, summaries, streaks

**🗄️Data Persistence**

All habits and completions are stored automatically in a local SQLite database (habits.db) in the project root. No manual saving is required — the app writes to the database after every change.

To start fresh, simply delete habits.db:

    rm habits.db   # macOS / Linux
    del habits.db  # Windows

The predefined sample habits will reload on the next launch.

**💡Usage Tips**
1. Habit names are case-insensitive — Exercise and exercise refer to the same habit.
2. Periodicity must be either daily or weekly — no other values are accepted.
3. Streaks are calculated automatically based on completion timestamps stored in the database.
4. The Struggling Habits report flags any habit with a current streak below 2 — useful for a quick daily check-in.

🐍 Python Version

Tested with Python 3.8, 3.10, and 3.12. No external libraries required beyond the standard library.

