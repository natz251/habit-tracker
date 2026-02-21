from tracker import HabitTracker
from storage import StorageHandler
from analytics import Analytics
from sample_data import setup_predefined_habits


def main():
    """
    Main CLI interface for the habit tracker.
    """
    storage = StorageHandler()
    tracker = HabitTracker()

    # Load existing habits or set up predefined ones
    loaded_habits = storage.load_habits()
    if loaded_habits:
        tracker.habits = loaded_habits
    else:
        setup_predefined_habits(tracker)
        storage.save_all_habits(tracker.habits)

    while True:
        print("\n" + "=" * 50)
        print("HABIT TRACKER MENU")
        print("=" * 50)
        print("1. Create New Habit")
        print("2. Complete Habit")
        print("3. View All Habits")
        print("4. Analyze Habits")
        print("5. Delete Habit")
        print("6. Exit")
        print("=" * 50)

        choice = input("Choose an option (1-6): ").strip()

        if choice == '1':
            print("\n--- Create New Habit ---")
            name = input("Enter habit name: ").strip()
            description = input("Enter habit description: ").strip()
            periodicity = input("Enter periodicity (daily/weekly): ").strip().lower()

            if periodicity not in ['daily', 'weekly']:
                print("Error: Periodicity must be 'daily' or 'weekly'")
                continue

            tracker.add_habit(name, description, periodicity)
            storage.save_all_habits(tracker.habits)
            print(f"✓ Habit '{name}' created successfully!")

        elif choice == '2':
            print("\n--- Complete Habit ---")
            name = input("Enter habit name to complete: ").strip()

            if tracker.complete_habit(name):
                storage.save_all_habits(tracker.habits)
                print(f"✓ Habit '{name}' marked as completed!")
            else:
                print(f"✗ Habit '{name}' not found.")

        elif choice == '3':
            print("\n--- All Habits ---")
            habits = Analytics.get_all_habits(tracker.habits)

            if not habits:
                print("No habits tracked yet.")
            else:
                for habit in habits:
                    print(f"\n• {habit.name.upper()}")
                    print(f"  Description: {habit.description}")
                    print(f"  Periodicity: {habit.periodicity}")
                    print(f"  Current Streak: {habit.get_current_streak()}")
                    print(f"  Longest Streak: {habit.get_longest_streak()}")
                    print(f"  Total Completions: {len(habit.completions)}")

        elif choice == '4':
            print("\n--- Analytics Menu ---")
            print("1. View All Habits Summary")
            print("2. View Habits by Periodicity")
            print("3. Get Longest Streak (All Habits)")
            print("4. Get Longest Streak (Specific Habit)")
            print("5. View Struggling Habits")

            analysis_choice = input("Choose analysis option (1-5): ").strip()

            if analysis_choice == '1':
                summary = Analytics.get_habit_summary(tracker.habits)
                print("\n--- Habits Summary ---")
                for habit_data in summary:
                    print(f"\n{habit_data['name'].upper()}")
                    print(f"  Periodicity: {habit_data['periodicity']}")
                    print(f"  Current Streak: {habit_data['current_streak']}")
                    print(f"  Longest Streak: {habit_data['longest_streak']}")
                    print(f"  Total Completions: {habit_data['total_completions']}")

            elif analysis_choice == '2':
                periodicity = input("Enter periodicity (daily/weekly): ").strip().lower()
                habits = Analytics.get_habits_by_periodicity(tracker.habits, periodicity)
                print(f"\n--- {periodicity.upper()} Habits ---")
                if habits:
                    for habit in habits:
                        print(f"• {habit.name} - Current Streak: {habit.get_current_streak()}")
                else:
                    print(f"No {periodicity} habits found.")

            elif analysis_choice == '3':
                longest = Analytics.get_longest_streak_all(tracker.habits)
                print(f"\n✓ Longest streak across all habits: {longest}")

            elif analysis_choice == '4':
                name = input("Enter habit name: ").strip()
                longest = Analytics.get_longest_streak_for_habit(tracker.habits, name)
                if longest > 0:
                    print(f"\n✓ Longest streak for '{name}': {longest}")
                else:
                    print(f"\n✗ Habit '{name}' not found or has no completions.")

            elif analysis_choice == '5':
                struggling = Analytics.get_struggling_habits(tracker.habits)
                print("\n--- Habits Needing Attention ---")
                if struggling:
                    for habit in struggling:
                        print(f"• {habit.name} - Current Streak: {habit.get_current_streak()}")
                else:
                    print("All habits are doing well!")

        elif choice == '5':
            print("\n--- Delete Habit ---")
            name = input("Enter habit name to delete: ").strip()

            if tracker.delete_habit(name):
                storage.save_all_habits(tracker.habits)
                print(f"✓ Habit '{name}' deleted successfully!")
            else:
                print(f"✗ Habit '{name}' not found.")

        elif choice == '6':
            print("\nSaving all changes...")
            storage.save_all_habits(tracker.habits)
            storage.close()
            print("Goodbye!")
            break

        else:
            print("Invalid choice. please try again.")


if __name__ == "__main__":
    main()