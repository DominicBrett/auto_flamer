"""Sends messages via in-game all-chat using global keyboard input."""
import keyboard
import logging
import time

log = logging.getLogger(__name__)

MAX_MESSAGE_LENGTH = 200


class ChatSender:
    """Sends a message to in-game all-chat by simulating keyboard input."""

    def __init__(self, keystroke_delay: float = 0.05):
        self.keystroke_delay = keystroke_delay

    def send_message(self, message: str) -> None:
        message = message[:MAX_MESSAGE_LENGTH]
        log.info("Sending flame: %s", message)
        keyboard.press_and_release('enter')
        time.sleep(0.4)
        keyboard.write(f"/all {message}", delay=self.keystroke_delay)
        time.sleep(0.2)
        keyboard.press_and_release('enter')
        log.info("Flame sent.")
