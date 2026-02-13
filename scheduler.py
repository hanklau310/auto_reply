# scheduler.py
import datetime, time, random
from core import run_bot
import persona_dex as current_persona

# CONFIGURATION
API_KEY = "YOUR_GEMINI_API_KEY"
START_HOUR = 18  # 6 PM
END_HOUR = 23    # 11 PM
MIN_WAIT = 15    # Minutes between sessions (min)
MAX_WAIT = 45    # Minutes between sessions (max)

def is_in_time_window():
    now = datetime.datetime.now()
    return START_HOUR <= now.hour < END_HOUR

print("Scheduler started. Waiting for the time window...")

while True:
    if is_in_time_window():
        print(f"Active Window: Starting bot at {datetime.datetime.now()}")
        run_bot(current_persona, API_KEY, "state.json")
        
        # Randomize next run
        wait_time = random.randint(MIN_WAIT, MAX_WAIT)
        print(f"Sleeping for {wait_time} minutes...")
        time.sleep(wait_time * 60)
    else:
        # Check every 10 minutes if we are in the window yet
        time.sleep(600)