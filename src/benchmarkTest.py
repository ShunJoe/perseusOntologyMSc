import time
import statistics
from SPARQLWrapper import SPARQLWrapper, JSON
import perseusCore as core

# --- DEFINITIONS ---
TEST_SUBJECT = "http://example.org/data#Pilot_John"
TEST_RESOURCE = "http://example.org/data#Route_Plan_A"
TEST_ACTION = "http://www.w3.org/ns/odrl/2/read"

# --- FUNCTIONS ---
def time_query():
    sparql = SPARQLWrapper(core.FUSEKI_QUERY_URL)
    sparql.setQuery(core.build_query(TEST_SUBJECT, TEST_ACTION, TEST_RESOURCE))
    sparql.setReturnFormat(JSON)
    start_time = time.time()
    sparql.query()
    end_time = time.time()
    return (end_time - start_time) * 1000  # Convert to milliseconds

# --- MAIN LOOP ---
if __name__ == "__main__":
    print("--- STARTING PERFORMANCE BENCHMARK ---")
    
    # 1. Warm-up
    print("Warming up JIT and Caches (10 runs)...")
    for _ in range(10):
        time_query()
        
    # 2. Measurement
    iterations = 10000
    print(f"Executing {iterations} measurement runs...")
    
    latencies = []
    for i in range(iterations):
        latencies.append(time_query())
    
    # 3. Statistics
    avg_latency = statistics.mean(latencies)
    min_latency = min(latencies)
    max_latency = max(latencies)
    std_dev = statistics.stdev(latencies)
    
    print("\n--- RESULTS ---")
    print(f"Total Runs: {iterations}")
    print(f"Average Latency: {avg_latency:.2f} ms")
    print(f"Min Latency:     {min_latency:.2f} ms")
    print(f"Max Latency:     {max_latency:.2f} ms")
    print(f"Std Deviation:   {std_dev:.2f} ms")