"""Entry point for auto_flamer.

Usage:
    python -m auto_flamer.main --summoner "YourSummonerName"

Monitors game state via the official Riot Live Client Data API and
automatically sends a funny, non-bannable flame message when you die.
"""
import argparse
import logging
import threading
from auto_flamer.auto_flamer import AutoFlamer

logging.basicConfig(
    level=logging.INFO,
    format="[auto_flamer] %(asctime)s %(levelname)s %(name)s: %(message)s",
    datefmt="%H:%M:%S",
)


def main():
    parser = argparse.ArgumentParser(
        prog="auto_flamer",
        description="Automatically flames your killer when you die in-game.",
    )
    parser.add_argument(
        "--summoner", required=True,
        help="Your in-game summoner name (used to detect your deaths)"
    )
    parser.add_argument(
        "--poll-interval", type=float, default=1.0,
        help="How often (in seconds) to check for new events (default: 1.0)"
    )
    args = parser.parse_args()

    flamer = AutoFlamer(
        player_summoner_name=args.summoner,
        poll_interval=args.poll_interval,
    )

    print(f"[auto_flamer] Monitoring for summoner: {args.summoner}")
    print("[auto_flamer] Running in background. Press Ctrl+C to stop.")

    thread = threading.Thread(target=flamer.start, daemon=True)
    thread.start()

    try:
        thread.join()
    except KeyboardInterrupt:
        print("\n[auto_flamer] Stopping...")
        flamer.stop()


if __name__ == "__main__":
    main()
