📡 WiFi Signal Strength Logger + Auto Graph Generator

Track your WiFi signal strength in real time and instantly generate a graph when logging stops.

This project helps you find the best WiFi spots in your room/house by logging signal strength every few seconds and creating a Signal vs Time graph automatically.

⭐ Features

✔ Logs WiFi signal strength (%) every 2 seconds
✔ Stores data in a CSV file (wifi_log.csv)
✔ Automatically displays a graph when you press CTRL + C
✔ Continues logging into an existing CSV (no file deletion needed)
✔ Simple and beginner-friendly Python script
✔ Perfect for home WiFi testing and network stability analysis

🛠️ Requirements

Python 3.x

matplotlib

Windows (using netsh)
(Android Termux version can also be created on request)

Install matplotlib:

pip install matplotlib

📥 Installation

Clone the repository:

git clone https://github.com/YOUR_USERNAME/YOUR_REPO.git
cd YOUR_REPO


Or manually download the .py file.

▶️ Usage

Run the script:

python wifi_logger_and_graph.py


You will see output like:

2025-11-24 14:22:10 | Signal: 82%
2025-11-24 14:22:12 | Signal: 79%
2025-11-24 14:22:14 | Signal: 74%


Walk around your house while it records signal strength.

📊 Generate graph automatically

When you are done, press:

CTRL + C


The script will immediately generate a Signal vs Time graph showing WiFi quality variations.

📁 Output Files
wifi_log.csv

Contains:

timestamp	signal_percent
2025-11-24 14:22:10	82
2025-11-24 14:22:12	79
2025-11-24 14:22:14	74
Graph Output

A window will open showing:

X-axis → Time

Y-axis → WiFi Signal %

Line graph showing stability/drops

🧠 How It Works

The script uses:

✔ netsh wlan show interfaces

This Windows command gives signal quality in percentage.

✔ Python Processing

Extracts signal %

Saves with timestamp

Plots using matplotlib

✔ Auto Graph Trigger

A KeyboardInterrupt (CTRL+C) launches the graph function.

📌 Example Use Cases

📶 Find strong WiFi spots in your home
📉 Detect sudden signal drops
📈 Monitor router stability over time
🏠 Test WiFi before placing your desk / bed / PC
🌐 Compare different rooms or floors
