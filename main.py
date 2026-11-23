# main.py
import argparse
import json
from datetime import datetime, timedelta, timezone
from rich.console import Console
from utils.aoc_client import AocClient

console = Console()

def main():
    parser = argparse.ArgumentParser(description="Advent of Code Toolkit")
    subparsers = parser.add_subparsers(dest="command")

    # ---- collect ----
    p_collect = subparsers.add_parser("collect")
    p_collect.add_argument("--day", "-d", type=int, required=True)
    p_collect.add_argument("--year", "-y", type=int, required=True)

    # ---- submit ----
    p_run = subparsers.add_parser("run")
    p_run.add_argument("--day", "-d", type=int, required=True)
    p_run.add_argument("--year", "-y", type=int, required=True)
    p_run.add_argument("--part", "-p", type=int, required=True, choices=[1,2])
    p_run.add_argument("--test", "-t", type=str, required=True,
                       help="Test mode: True/False")

    # ---- stars ----
    p_stars = subparsers.add_parser("stars", help="When each star was earned (US Eastern)")
    p_stars.add_argument("--year", "-y", type=int, required=True)
    p_stars.add_argument("--day", "-d", type=int)
    p_stars.add_argument("--json", action="store_true", help="Machine-readable output")

    args = parser.parse_args()

    if args.command == "stars":
        show_stars(args.year, args.day, args.json)
        return

    console.rule("[bold blue]Advent of Code (AOC) Toolkit")
    if args.command == "collect":
        # Only fetching from adventofcode.com needs the session token.
        AocClient.load().collect_day(args.year, args.day)

    elif args.command == "run":
        test_bool = args.test.lower() == "true"
        AocClient.run_solution(args.year, args.day, args.part, test_bool)

    else:
        parser.print_help()

# Puzzles run on US Eastern time, which is UTC-5 all of December.
EASTERN = timezone(timedelta(hours=-5))

def show_stars(year: int, day: int | None, as_json: bool):
    stars = AocClient.load().fetch_stars(year)
    if day is not None:
        stars = {day: stars.get(day, {})}
    out = {
        str(d): {f"part{p}": datetime.fromtimestamp(ts, EASTERN).isoformat() for p, ts in sorted(parts.items())}
        for d, parts in sorted(stars.items())
    }
    if as_json:
        print(json.dumps({"year": year, "days": out}, indent=2))
        return
    for d, parts in out.items():
        console.print(f"Day {d:>2}  " + "  ".join(f"{p}: {t}" for p, t in parts.items()) if parts else f"Day {d:>2}  no stars")

if __name__ == "__main__":
    main()
