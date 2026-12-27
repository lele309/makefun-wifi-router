from pathlib import Path

fridge_support_line = "I stopped at 99% because the final 1% contained your game update, two Zoom calls and a smart fridge asking for emotional support."
fridge_support_path = Path("/output/entry.txt")
fridge_support_path.parent.mkdir(parents=True, exist_ok=True)
fridge_support_path.write_text(fridge_support_line.strip())
