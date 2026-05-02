#!/usr/bin/env python3
from dotenv import load_dotenv
load_dotenv()

import argparse
import time
import sys
from tracker import CategoryTracker
from config import TRACK_INTERVAL


def track_continuous(tracker):
    print("App Tracker started. Press Ctrl+C to stop.")
    print("Tracking by category...")
    print()

    try:
        while True:
            tracker.track()
            time.sleep(TRACK_INTERVAL)

    except KeyboardInterrupt:
        print("\n\nStopping tracker...")
        tracker.save()
        print("\nTracking stopped. Data saved.\n")
        print(tracker.get_summary())


def track_for_duration(tracker, duration_minutes):
    duration_seconds = duration_minutes * 60
    print(f"Tracking for {duration_minutes} minutes...")
    print()

    start_time = time.time()
    while time.time() - start_time < duration_seconds:
        tracker.track()
        time.sleep(TRACK_INTERVAL)

    tracker.save()
    print(f"\nTracking complete after {duration_minutes} minutes.\n")
    print(tracker.get_summary())


def interactive_menu():
    tracker = CategoryTracker()

    while True:
        print("\nApp Tracker - Category Based")
        print("=" * 40)
        print("1. Start continuous tracking")
        print("2. Track for 15 minutes")
        print("3. Track for 30 minutes")
        print("4. Track for 60 minutes")
        print("5. View current summary")
        print("6. Reset all data")
        print("7. Exit")
        print("=" * 40)

        choice = input("\nChoose an option (1-7): ").strip()

        try:
            if choice == '1':
                track_continuous(tracker)
                break
            elif choice == '2':
                track_for_duration(tracker, 15)
            elif choice == '3':
                track_for_duration(tracker, 30)
            elif choice == '4':
                track_for_duration(tracker, 60)
            elif choice == '5':
                print("\n" + tracker.get_summary())
            elif choice == '6':
                confirm = input("Are you sure you want to reset all data? (y/N): ").lower()
                if confirm == 'y':
                    tracker.reset()
                    print("All data has been reset.")
                else:
                    print("Reset cancelled.")
            elif choice == '7':
                print("Goodbye!")
                break
            else:
                print("Invalid choice. Please select 1-7.")

        except KeyboardInterrupt:
            print("\nGoodbye!")
            break


def main():
    parser = argparse.ArgumentParser(
        description='App Tracker - Track screen time by category',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  python main.py                    # Interactive mode
  python main.py --continuous       # Start tracking now
  python main.py --track 30         # Track for 30 minutes
  python main.py --view             # Show summary
  python main.py --reset            # Reset data
        """
    )

    parser.add_argument('--continuous', '-c', action='store_true',
                       help='Start continuous tracking')
    parser.add_argument('--track', '-t', type=int, metavar='MINUTES',
                       help='Track for specified minutes then exit')
    parser.add_argument('--view', '-v', action='store_true',
                       help='View current usage summary')
    parser.add_argument('--reset', '-r', action='store_true',
                       help='Reset all tracking data')

    args = parser.parse_args()
    tracker = CategoryTracker()

    if args.view:
        print("\n" + tracker.get_summary())

    elif args.reset:
        confirm = input("Are you sure you want to reset all data? (y/N): ").lower()
        if confirm == 'y':
            tracker.reset()
            print("All tracking data has been reset.")
        else:
            print("Reset cancelled.")

    elif args.track:
        track_for_duration(tracker, args.track)

    elif args.continuous:
        track_continuous(tracker)

    else:
        interactive_menu()


if __name__ == "__main__":
    main()
