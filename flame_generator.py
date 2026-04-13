"""Generates funny, non-bannable flame messages."""
import random
from auto_flamer.word_lists import (
    ARE_ADJECTIVES, ARE_NOUNS,
    ARE_NOT_ADJECTIVES, ARE_NOT_NOUNS,
    SHOULD_VERBS, SHOULD_ADVERBS_NOUNS,
    SHOULD_NOT_VERBS, SHOULD_NOT_ADVERBS_NOUNS,
)


class FlameGenerator:
    """Generates messages in the format:
    {Champion}, you {are/aren't} a {adjective} {noun} and you {should/shouldn't} {verb} {noun}
    """

    def generate(self, champion_name: str) -> str:
        use_are = random.random() >= 0.5
        use_should = random.random() >= 0.5

        if use_are:
            adj = random.choice(ARE_ADJECTIVES)
            noun = random.choice(ARE_NOUNS)
            are_part = f"you are a {adj} {noun}"
        else:
            adj = random.choice(ARE_NOT_ADJECTIVES)
            noun = random.choice(ARE_NOT_NOUNS)
            are_part = f"you are not a {adj} {noun}"

        if use_should:
            verb = random.choice(SHOULD_VERBS)
            adv = random.choice(SHOULD_ADVERBS_NOUNS)
            should_part = f"you should {verb} {adv}"
        else:
            verb = random.choice(SHOULD_NOT_VERBS)
            adv = random.choice(SHOULD_NOT_ADVERBS_NOUNS)
            should_part = f"you should not {verb} {adv}"

        return f"{champion_name}, {are_part} and {should_part}"
