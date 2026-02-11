#!/usr/bin/env python3
"""
Pomodoro Timer

Usage:
  # Default Pomodoro (25min work, 5min break):
  ./pomodoro.py

  # Custom durations in minutes:
  ./pomodoro.py --work 50 --break 10 --cycles 2

Options:
  --work N     Work duration in minutes (default: 25)
  --break N    Break duration in minutes (default: 5)
  --cycles N   Number of cycles (default: 1)

Features:
  - Counts down work and break periods
  - Displays time remaining with ANSI escape codes
  - Emits console bell (\a) at each transition

"""
import time
import argparse
import sys

# ANSI escape codes for clearing line and carriage return
CLEAR_LINE = '\033[2K'
CARRIAGE_RETURN = '\r'


def countdown(minutes, label):
    total_seconds = minutes * 60
    try:
        for remaining in range(total_seconds, -1, -1):
            mins, secs = divmod(remaining, 60)
            time_str = f"{mins:02d}:{secs:02d}"
            sys.stdout.write(f"{CLEAR_LINE}{CARRIAGE_RETURN}{label}: {time_str}")
            sys.stdout.flush()
            time.sleep(1)
    except KeyboardInterrupt:
        print(f"\nInterrupted during {label}.")
        sys.exit(0)
    # Bell sound
    sys.stdout.write('\a')
    sys.stdout.flush()
    print(f"\n{label} complete!\n")


def main():
    parser = argparse.ArgumentParser(description='Pomodoro Timer')
    parser.add_argument('--work', type=int, default=25,
                        help='Work duration in minutes (default: 25)')
    parser.add_argument('--break', type=int, default=5,
                        dest='break_duration',
                        help='Break duration in minutes (default: 5)')
    parser.add_argument('--cycles', type=int, default=1,
                        help='Number of work/break cycles (default: 1)')
    args = parser.parse_args()

    for cycle in range(1, args.cycles + 1):
        print(f"Cycle {cycle}/{args.cycles}")
        # Work period
        countdown(args.work, 'Work')
        # Break period, skip break after last cycle
        if cycle < args.cycles:
            countdown(args.break_duration, 'Break')

    print("All cycles complete. Good job!")

if __name__ == '__main__':
    main()
