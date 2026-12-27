from pathlib import Path

blink_reason = "I froze at 99% because the last 1% was your 4GB update, three video calls, and a fridge livestreaming itself — even a router needs to blink."
blink_path = Path("/output/entry.txt")
blink_path.parent.mkdir(parents=True, exist_ok=True)
blink_path.write_text(blink_reason.strip())
