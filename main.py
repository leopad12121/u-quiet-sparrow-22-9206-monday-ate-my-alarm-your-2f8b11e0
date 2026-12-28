"""Monday Ate My Alarm: Your Funniest One-Line Excuse.

One line, printed exactly once. The excuse is told by the alarm
itself: after 18,742 screams since 2019, the sleeper answered one
Monday by gnawing through the snooze button like a stale bagel. The
machine did its job; it just got bitten for it.

Revision history:
- Draft: "I am your 6:30 alarm and I have screamed 18,742 times
  since 2019, but this Monday you finally answered by chewing
  through my snooze button like a stale bagel."
- Revision 1: cut "finally", opened with a semicolon, so the
  confession reads like a dry maintenance log instead of a complaint.
- Revision 2: "chewing" became "gnawing" — chewing is for food,
  gnawing is what a desperate animal does to furniture, and the
  sleeper should sound feral, not hungry.
"""

LINE = (
    "I am your 6:30 alarm; I have screamed 18,742 times since 2019, "
    "but this Monday you answered by gnawing through my snooze "
    "button like a stale bagel."
)


def main() -> None:
    print(LINE)


if __name__ == "__main__":
    main()
