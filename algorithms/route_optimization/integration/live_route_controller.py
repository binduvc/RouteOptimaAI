
import subprocess
import sys
import time
from pathlib import Path

# Integration folder
FOLDER = Path(__file__).parent

# Existing scripts
PREPARE_SCRIPT = FOLDER / "prepare_ai_traffic.py"
OPTIMIZER_SCRIPT = FOLDER / "ai_route_optimizer.py"

# Refresh interval
REFRESH_SECONDS = 3


def run_script(script):
    result = subprocess.run(
        [sys.executable, str(script)],
        capture_output=True,
        text=True
    )

    if result.returncode != 0:
        print("ERROR:", script.name)
        print(result.stderr)
        return False

    print(result.stdout)
    return True


print("===== ROUTE OPTIMA AI LIVE CONTROLLER =====")
print("Automatic route updates started.")
print("Press CTRL + C to stop.\n")

try:
    while True:
        print("\n--------------------------------")
        print("Checking latest traffic data...")

        # Step 1: Convert latest camera data
        if run_script(PREPARE_SCRIPT):

            # Step 2: Calculate optimized route
            run_script(OPTIMIZER_SCRIPT)

        print(f"\nNext update in {REFRESH_SECONDS} seconds.")
        time.sleep(REFRESH_SECONDS)

except KeyboardInterrupt:
    print("\nLive route controller stopped.")
