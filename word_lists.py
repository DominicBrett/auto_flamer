"""Word lists for flame message generation.

ARE_* lists: used with "you are a {adj} {noun}" - must be clearly negative/silly
ARE_NOT_* lists: used with "you aren't a {adj} {noun}" - must be clearly positive
  (so "you aren't a {positive}" = insult)

SHOULD_* lists: used with "you should {verb} {noun}" - silly/odd actions
SHOULD_NOT_* lists: used with "you shouldn't {verb} {noun}" - positive actions
  (so "you shouldn't {positive}" = insult)
"""

# Words to never appear in ARE lists (would cause "you are a great player" etc.)
COMPLIMENT_WORDS = {
    "great", "brilliant", "amazing", "fantastic", "wonderful", "excellent",
    "superb", "magnificent", "skilled", "talented", "fast", "quick", "sharp",
    "clever", "smart", "intelligent", "brave", "strong", "mighty", "powerful",
    "fierce", "legendary", "epic", "heroic", "champion", "master", "pro",
    "elite", "godlike", "beast", "monster", "incredible", "awesome", "perfect",
    "beautiful", "handsome", "stunning", "glorious",
}

# ARE adjectives: clearly negative/silly (british-flavoured insults)
# Used as: "you are a {adj} {noun}" -> insult
ARE_ADJECTIVES = [
    "damp", "soggy", "wet", "limp", "crusty", "mouldy", "manky", "grotty",
    "pongy", "slimy", "floppy", "wobbly", "musty", "tatty", "scruffy",
    "mucky", "dribbly", "squelchy", "lumpy", "wonky", "naff", "poxy",
    "dodgy", "stodgy", "clammy",
]

# ARE nouns: clearly negative/silly (british-flavoured)
# Used as: "you are a {adj} {noun}" -> insult
ARE_NOUNS = [
    "cloth", "wipe", "flannel", "noodle", "biscuit", "pudding", "sausage",
    "lettuce", "cabbage", "muppet", "numpty", "plonker", "pillock", "wallop",
    "twit", "nincompoop", "turnip", "radish", "sock", "flannel", "teabag",
    "crumpet", "dumpling", "wobble", "sprout",
]

# ARE_NOT adjectives: clearly positive (so "you aren't a {positive} {noun}" = insult)
ARE_NOT_ADJECTIVES = [
    "fast", "sharp", "clever", "brave", "skilled", "tough", "mighty",
    "fierce", "brilliant", "legendary", "elite", "fearless", "cunning",
    "swift", "nimble",
]

# ARE_NOT nouns: clearly positive
ARE_NOT_NOUNS = [
    "runner", "warrior", "champion", "hero", "genius", "player", "legend",
    "fighter", "tactician", "marksman", "duelist", "strategist", "titan",
    "ace", "mastermind",
]

# SHOULD verbs: silly/odd actions (so "you should {verb} {noun}" = funny insult)
SHOULD_VERBS = [
    "eat", "lick", "cuddle", "sniff", "chase", "tickle", "juggle",
    "befriend", "serenade", "collect", "wrestle", "hug", "wave at",
    "knit", "smell",
]

# SHOULD nouns/adverbs: odd objects/targets
SHOULD_ADVERBS_NOUNS = [
    "bread", "a lamp", "a pigeon", "your keyboard", "a traffic cone",
    "some socks", "a bin lid", "a garden gnome", "a teapot", "the carpet",
    "a broom", "a shopping trolley", "a sandwich", "the curtains",
    "a doorknob",
]

# SHOULD_NOT verbs: positive/normal actions (so "you shouldn't {verb}" = insult)
SHOULD_NOT_VERBS = [
    "play", "think", "breathe", "try", "compete", "speak", "exist",
    "queue", "stream", "coach", "strategise", "lead", "decide", "perform",
    "participate",
]

# SHOULD_NOT nouns/adverbs: positive contexts
SHOULD_NOT_ADVERBS_NOUNS = [
    "ranked", "ever again", "in public", "near a keyboard", "professionally",
    "today", "this season", "on camera", "at chess", "near a computer",
    "without supervision", "competitively", "online", "unsupervised",
    "at all",
]
