import time
from datetime import datetime
import megartd # Sequent Microsystems RTD Library

# Configuration
STACK_ID = 0 
FILENAME = "RTD.log"
INTERVAL = 5 

print(f"Logging data to {FILENAME}. Press Ctrl+C to exit.")

try:
    while True:
        now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        
        # Header for the entry
        log_entry = f"--- Scan at {now} ---\n"
        
        # Read all 8 channels
        for ch in range(1, 4):
            try:
                temp = megartd.get(STACK_ID, ch)
                log_entry += f"Channel {ch}: {temp:.2f}°C\n"
            except Exception:
                log_entry += f"Channel {ch}: SENSOR ERROR\n"
        
        log_entry += "---------------------------\n\n"

        # Append to the text file
        with open(FILENAME, "a") as f:
            f.write(log_entry)
        
        print(f"Saved entry at {now}")
        time.sleep(INTERVAL)

except KeyboardInterrupt:
    print("\nLogging stopped.")