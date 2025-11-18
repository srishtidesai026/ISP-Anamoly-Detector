from prometheus_client import start_http_server, Gauge
import pandas as pd
import time



# Define Prometheus metric
internet_speed_gauge = Gauge('internet_speed_mbps', 'Internet speed in Mbps')

# CSV file path
CSV_FILE = 'internet_speed.csv'

def update_metrics():
    df = pd.read_csv(CSV_FILE)
    
    # Assuming CSV has columns: time, internet_speed
    for _, row in df.iterrows():
        # You can also add labels if needed
        internet_speed_gauge.set(row['Internet_speed'])

if __name__ == "__main__":
    # Start Prometheus HTTP server on port 8000
    start_http_server(8000)
    print("Exporter running on http://localhost:8000/metrics")
    
    while True:
        update_metrics()
        time.sleep(10)  # Update every 10 seconds

