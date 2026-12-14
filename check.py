"""Exercise the compatibility constraint of this synthetic consumer."""
import json
from pathlib import Path

version = json.loads(Path("package-lock.json").read_text())["packages"]["node_modules/is-number"]["version"]
if not version.startswith("6."):
    raise SystemExit("Fixture requires is-number 6.x")
