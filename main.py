
import os
import json
from datetime import datetime, timezone

def main():
    print("================================")
    print("       ARDI AUTOPILOT")
    print("================================")

    now = datetime.now(timezone.utc)

    status = {
        "system": "ARDI AUTOPILOT",
        "status": "RUNNING",
        "target_daily_shorts": 2,
        "date": now.strftime("%Y-%m-%d"),
        "time_utc": now.isoformat(),
        "youtube_upload": "NOT_CONFIGURED",
        "video_generation": "NOT_CONFIGURED"
    }

    os.makedirs("data", exist_ok=True)

    with open("data/status.json", "w") as file:
        json.dump(status, file, indent=4)

    print(json.dumps(status, indent=4))
    print("System check completed.")

if __name__ == "__main__":
    main()
