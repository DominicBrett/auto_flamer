"""Monitors game state via the official Riot Live Client Data API.

Uses https://127.0.0.1:2999/liveclientdata/ - Riot's official API designed
for third-party tools. Reading game data this way is Vanguard-compliant.
"""
import re
import requests
import urllib3
from dataclasses import dataclass, field
from typing import List, Optional

urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)


# Pattern to identify non-champion entities (minions, turrets, etc.)
_NON_CHAMPION_PATTERN = re.compile(
    r"^(Minion|Turret|Dragon|Baron|Herald|Plant|Nexus|Inhib)",
    re.IGNORECASE,
)

LIVE_CLIENT_API_BASE = "https://127.0.0.1:2999/liveclientdata"


@dataclass
class DeathEvent:
    killer_champion: Optional[str]
    timestamp: float = 0.0


class GameMonitor:
    def __init__(self, player_summoner_name: str, poll_interval: float = 1.0):
        self.player_summoner_name = player_summoner_name
        self.poll_interval = poll_interval

    def fetch_active_player_name(self) -> Optional[str]:
        """Returns the local player's in-game summoner name from the Live Client API."""
        try:
            response = requests.get(
                f"{LIVE_CLIENT_API_BASE}/activeplayername",
                verify=False,
                timeout=2,
            )
            return response.json()
        except Exception:
            return None

    def fetch_players(self) -> List[dict]:
        """Fetches all players in the current game from the Live Client Data API."""
        try:
            response = requests.get(
                f"{LIVE_CLIENT_API_BASE}/playerlist",
                verify=False,
                timeout=2,
            )
            return response.json()
        except Exception:
            return []

    def fetch_events(self) -> List[dict]:
        """Fetches events from the Live Client Data API."""
        try:
            response = requests.get(
                f"{LIVE_CLIENT_API_BASE}/eventdata",
                verify=False,
                timeout=2,
            )
            data = response.json()
            return data.get("Events", [])
        except Exception:
            return []

    def extract_deaths_from_events(
        self, events: List[dict], last_processed_time: float
    ) -> List[DeathEvent]:
        """Parses raw event list and returns DeathEvents where player was killed."""
        deaths = []
        for event in events:
            if event.get("EventName") != "ChampionKill":
                continue
            event_time = event.get("EventTime", 0)
            if event_time <= last_processed_time:
                continue
            victim = event.get("VictimName", "")
            killer = event.get("KillerName", "")
            my_base_name = self.player_summoner_name.split("#")[0]
            if victim != self.player_summoner_name and victim != my_base_name:
                continue
            killer_name = event.get("KillerName", "")
            killer_champion = killer_name if self.is_champion_name(killer_name) else None
            deaths.append(DeathEvent(
                killer_champion=killer_champion,
                timestamp=event_time,
            ))
        return deaths

    def resolve_champion_name(self, summoner_name: str) -> Optional[str]:
        """Returns the champion name for a given summoner name, or None if not found."""
        base = summoner_name.split("#")[0]
        for player in self.fetch_players():
            sn = player.get("summonerName", "")
            if sn == summoner_name or sn == base or sn.split("#")[0] == base:
                return player.get("championName") or None
        return None

    def is_champion_name(self, name: str) -> bool:
        """Returns True if the name looks like a champion (not a minion/turret)."""
        if not name:
            return False
        return not bool(_NON_CHAMPION_PATTERN.match(name))
