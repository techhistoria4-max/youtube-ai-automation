from pathlib import Path
import os
import sys

def main():
    print("YouTube AI automation starter is ready.")
    print("This workflow is intentionally in safe starter mode.")
    print("No account is accessed and no video is uploaded.")
    missing = [
        name for name in ("GEMINI_API_KEY", "YOUTUBE_CLIENT_ID",
                          "YOUTUBE_CLIENT_SECRET", "YOUTUBE_REFRESH_TOKEN")
        if not os.getenv(name)
    ]
    if missing:
        print("Not configured yet (expected at this stage): " + ", ".join(missing))
    print("Next: configure OAuth securely, then add and test the production pipeline.")

if __name__ == "__main__":
    main()
