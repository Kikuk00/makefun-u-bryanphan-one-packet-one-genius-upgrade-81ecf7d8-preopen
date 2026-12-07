"""One Packet, One Genius Upgrade.

Writes one vivid sentence naming the single best real-world upgrade
that turns a packet of instant noodles into a restaurant-grade bowl.
Standard library only.
"""

import os

SENTENCE = (
    "Whisk tahini and black vinegar into the hot broth until it turns silky, "
    "and each noodle glistens with a nutty, tangy gloss no packet seasoning can fake."
)


def main() -> None:
    assert 1 <= len(SENTENCE) <= 180, f"sentence is {len(SENTENCE)} chars"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(SENTENCE)


if __name__ == "__main__":
    main()
