"""Main orchestrator for the auto_flamer tool.

Monitors game state and sends flame messages on player death.
Runs in the background without disrupting gameplay.
"""
import logging
import random
import time
from typing import Optional
from auto_flamer.flame_generator import FlameGenerator
from auto_flamer.game_monitor import GameMonitor, DeathEvent
from auto_flamer.chat_sender import ChatSender

log = logging.getLogger(__name__)


class AutoFlamer:
    """Monitors game state and auto-flames the killer on player death."""

    def __init__(
        self,
        player_summoner_name: str,
        poll_interval: float = 1.0,
    ):
        self.player_summoner_name = player_summoner_name
        self.is_running = False
        self._last_processed_time = 0.0

        self.game_monitor = GameMonitor(
            player_summoner_name=player_summoner_name,
            poll_interval=poll_interval,
        )
        self.flame_generator = FlameGenerator()
        self.chat_sender = ChatSender()

    def _resolve_summoner_name(self) -> None:
        """Auto-detects the player's in-game name from the Live Client API."""
        detected = self.game_monitor.fetch_active_player_name()
        if detected:
            if detected != self.player_summoner_name:
                log.info(
                    "Auto-detected in-game name %r (overrides supplied %r).",
                    detected, self.player_summoner_name,
                )
            self.player_summoner_name = detected
            self.game_monitor.player_summoner_name = detected
        else:
            log.info("Could not auto-detect name — using supplied name %r.", self.player_summoner_name)

    def start(self) -> None:
        """Starts the background monitoring loop."""
        import keyboard
        keyboard.add_hotkey("ctrl+l", self._on_manual_flame)
        log.info("Hotkey ctrl+l registered — press to flame a random player.")
        self.is_running = True
        self._resolve_summoner_name()
        self._seed_last_processed_time()
        log.info("Monitoring started for %r. Only new deaths will trigger flames.", self.player_summoner_name)
        self._run_loop()

    def _on_manual_flame(self) -> None:
        """Flames a random player in the current game (triggered by Ctrl+L)."""
        players = self.game_monitor.fetch_players()
        others = [
            p for p in players
            if p.get("summonerName") != self.player_summoner_name
        ]
        if not others:
            log.info("Manual flame: no other players found (is a game running?).")
            return
        target = random.choice(others)
        champion = target.get("championName") or target.get("summonerName")
        log.info("Manual flame — targeting %s", champion)
        message = self.flame_generator.generate(champion)
        self.chat_sender.send_message(message)

    def stop(self) -> None:
        """Stops the monitoring loop."""
        self.is_running = False

    def _seed_last_processed_time(self) -> None:
        """Fast-forwards past all existing events so we don't replay old deaths."""
        events = self.game_monitor.fetch_events()
        if events:
            latest = max(e.get("EventTime", 0) for e in events)
            self._last_processed_time = latest
            log.info("Skipping %d existing events (latest at t=%.1fs).", len(events), latest)

    def _run_loop(self) -> None:
        """Main poll loop - runs while is_running is True."""
        while self.is_running:
            events = self.game_monitor.fetch_events()
            deaths = self.game_monitor.extract_deaths_from_events(
                events, self._last_processed_time
            )
            for death in deaths:
                self._on_death(death)
            # Advance past all seen events to avoid re-processing them
            if events:
                latest = max(e.get("EventTime", 0) for e in events)
                if latest > self._last_processed_time:
                    self._last_processed_time = latest
            self._sleep(self.game_monitor.poll_interval)

    def _on_death(self, event: DeathEvent) -> None:
        """Handles a death event by generating and sending a flame message."""
        if event.killer_champion is None:
            log.info("Killed by non-champion, skipping.")
            return
        champion = self.game_monitor.resolve_champion_name(event.killer_champion) or event.killer_champion
        log.info("Killed by %s (%s) — waiting 2s for death screen...", champion, event.killer_champion)
        self._sleep(2.0)
        message = self.flame_generator.generate(champion)
        print(f"\n>>> FLAME >>> {message}\n")
        self.chat_sender.send_message(message)

    def _sleep(self, seconds: float) -> None:
        time.sleep(seconds)
