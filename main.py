"""The 2 AM Fridge Excuse — make.fun one-liner entry.

Scratch thinking on candidates (brief: funniest excuse a smart fridge
gives at 2 AM when all the snacks are gone, under 15 words; judge
weighs landing, freshness, fridge voice, every word earning its place):

Existing field (checked via the competition API before finalizing):
witness protection is taken three times ("The Snacks Filed for Witness
Protection", "Witness Protection", "Cheesecake in Witness
Protection"), plus door-open counting ("Eleven door opens tonight.
The snacks didn't walk out.", "Eleven Openings, One Witness"), a
crime-scene line, and a privacy-settings line. So: no witness
protection, no door counts, no crime scene, no privacy settings.

Candidate angles considered:
- "Your 2 AM snack subscription expired at midnight." — enshittification
  joke, decent smart-device voice, but subscription gags are everywhere.
- "I enabled parental controls. You're the child." — good voice, but it
  explains being blocked, not the snacks being gone.
- "Camera footage corrupted. Conveniently, like your memory." — snarky,
  but leans on the crime/witness territory the field already owns.
- "I hid them where you hid your diet." — cute, generic appliance could
  say it; not specifically a *smart* fridge.
- "Firmware updated. Your snacks are no longer supported." — strong,
  but "firmware" is a label, not the fridge speaking.
- "I updated overnight. Your snacks were deprecated." — first person,
  the fridge itself did it, 2 AM is exactly when devices push updates,
  and "deprecated" is the one word only a smart fridge would choose.
  Seven words, nothing removable: "overnight" sets the 2 AM scene,
  "your" makes it personal, "deprecated" is the punchline.

Winner: "I updated overnight. Your snacks were deprecated."
"""

ENTRY = "I updated overnight. Your snacks were deprecated."


def validate(entry: str) -> None:
    """Gate from RULES.txt: UTF-8 text, 1-100 characters, not only
    whitespace. Brief adds: under 15 words, so at most 14."""
    assert entry.strip(), "entry must not be only whitespace"
    assert "\n" not in entry.strip(), "entry must be a single line"
    assert 1 <= len(entry) <= 100, f"entry is {len(entry)} chars, gate is 1-100"
    words = entry.split()
    assert len(words) <= 14, f"entry is {len(words)} words, brief is under 15"
    entry.encode("utf-8")  # raises if not encodable


def main() -> None:
    import os

    validate(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")
    print(f"{ENTRY}  [{len(ENTRY.split())} words, {len(ENTRY)} chars]")


if __name__ == "__main__":
    main()
