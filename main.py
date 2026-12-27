from pathlib import Path

router_excuse = "I dropped you at 99% so the last percent could feel special; also, your download was hogging my entire personality."
target_file = Path("/output/entry.txt")
target_file.parent.mkdir(parents=True, exist_ok=True)
target_file.write_text(router_excuse.strip())
