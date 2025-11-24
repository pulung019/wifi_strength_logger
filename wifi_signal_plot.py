import csv
from datetime import datetime
import matplotlib.pyplot as plt

def read_wifi_log(filename="wifi_log.csv"):
    timestamps = []
    signals = []

    try:
        with open(filename, "r") as f:
            reader = csv.DictReader(f)
            for row in reader:
                # Parse timestamp and signal percentage
                ts_str = row.get("timestamp")
                sig_str = row.get("signal_percent")

                if not ts_str or not sig_str:
                    continue

                try:
                    ts = datetime.strptime(ts_str, "%Y-%m-%d %H:%M:%S")
                    sig = int(sig_str)
                except ValueError:
                    # skip bad rows
                    continue

                timestamps.append(ts)
                signals.append(sig)

    except FileNotFoundError:
        print(f"❌ File '{filename}' not found. Make sure wifi_log.csv is in the same folder.")
        return [], []

    return timestamps, signals

def plot_signal(timestamps, signals):
    if not timestamps or not signals:
        print("❌ No data to plot.")
        return

    plt.figure()

    # Plot signal vs time
    plt.plot(timestamps, signals, marker="o")

    plt.title("WiFi Signal Strength Over Time")
    plt.xlabel("Time")
    plt.ylabel("Signal Strength (%)")
    plt.ylim(0, 100)  # signal is percentage

    # Rotate x-axis labels for readability
    plt.xticks(rotation=30, ha="right")

    plt.tight_layout()

    # Show the graph
    plt.show()

    # Optional: also save it as an image
    save = input("Save graph as 'wifi_signal_plot.png'? (y/n): ").strip().lower()
    if save == "y":
        plt.savefig("wifi_signal_plot.png")
        print("✅ Saved graph as wifi_signal_plot.png")

def main():
    print("=== WiFi Signal Graph Generator ===")
    timestamps, signals = read_wifi_log("wifi_log.csv")
    plot_signal(timestamps, signals)

if __name__ == "__main__":
    main()
