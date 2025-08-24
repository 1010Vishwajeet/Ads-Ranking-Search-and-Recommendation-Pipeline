
from prometheus_client import start_http_server, Gauge
import random
import time

# Create Prometheus metrics to track latency and throughput
REQUEST_LATENCY = Gauge('ads_request_latency_seconds', 'Latency of ad ranking requests')
REQUEST_THROUGHPUT = Gauge('ads_request_throughput_qps', 'Throughput of ad ranking requests (queries per second)')

def simulate_metrics():
    while True:
        latency = random.uniform(0.03, 0.07)  # simulate 30-70 ms latency
        throughput = random.randint(80, 120)  # simulate 80-120 QPS

        REQUEST_LATENCY.set(latency)
        REQUEST_THROUGHPUT.set(throughput)

        time.sleep(5)

if __name__ == "__main__":
    start_http_server(9100)
    print("Prometheus metrics exporter started on port 9100...")
    simulate_metrics()
