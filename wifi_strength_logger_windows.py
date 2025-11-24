import subprocess
import time
import csv
import os
from datetime import datetime


def get_wifi_signal_windows():
    """
    Returns WiFi signal strength in % on Windows using 'netsh'.
    If not connected, returns None.
    """
    try:
        result = subprocess.run(
            ["netsh", "wlan", "show", "interfaces"],
            capture_output=True,
            text=True
        )
        output = result.stdout

        for line in output.splitlines():
            line = line.strip()
            if line.startswith("Signal"):
                # Example line: "Signal                   : 85%"
                parts = line.split(":")
                if len(parts) >= 2:
                    percent_str = parts[1].strip().replace("%", "")
                    return int(percent_str)
        return None
    except Exception as e:
        print("Error reading WiFi signal:", e)
        return None

def print_signal_bar(percent, width=20):
    """Prints a simple text bar for signal strength."""
    filled = int((percent / 100) * width)
    bar = "█" * filled + "░" * (width - filled)
    return bar

def main():
    print("=== WiFi Strength Logger (Windows) ===")
    print("This will log WiFi signal to wifi_log.csv every 2 seconds.")
    print("Press Ctrl + C to stop.\n")

    filename = "wifi_log.csv"

    # Create CSV file and write header (if not existing)
    if not os.path.exists(filename):
        with open(filename, "w", newline="") as f:
            writer = csv.writer(f)
            writer.writerow(["timestamp", "signal_percent"])
        print(f"Created new log file: {filename}")
    else:
        print(f"Appending to existing log file: {filename}")

    try:
        while True:
            signal = get_wifi_signal_windows()
            now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

            if signal is not None:
                bar = print_signal_bar(signal)
                print(f"{now} | Signal: {signal:3d}%  {bar}")

                # Append to CSV
                with open(filename, "a", newline="") as f:
                    writer = csv.writer(f)
                    writer.writerow([now, signal])
            else:
                print(f"{now} | Not connected to WiFi or could not read signal.")

            time.sleep(2)  # log every 2 seconds

    except KeyboardInterrupt:
        print("\nStopped logging. Check wifi_log.csv for data.")

if __name__ == "__main__":
    main()
