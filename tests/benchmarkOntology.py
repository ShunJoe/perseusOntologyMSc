# tests/benchmarkOntologyTest.py
import time
import statistics
from src.perseusCore import build_query, execute_ask_query
import tests.changeState as stateChanger

# --- DEFINITIONS ---
TEST_SUBJECT = "http://example.org/data#Pilot_John"
TEST_RESOURCE = "http://example.org/data#Route_Plan_A"
TEST_ACTION = "http://www.w3.org/ns/odrl/2/read"
VISIT_URI = "http://example.org/data#Visit_123"

# --- FUNCTIONS ---
def time_query():
    """Constructs and executes a single query, returning the elapsed execution latency."""
    start_time = time.perf_counter()
    query_string = build_query(TEST_SUBJECT, TEST_ACTION, TEST_RESOURCE)
    execute_ask_query(query_string)
    end_time = time.perf_counter()
    
    return (end_time - start_time) * 1000  # Convert to milliseconds

# --- MAIN EXECUTION ---
if __name__ == "__main__":
    stateChanger.update_state(VISIT_URI, "PilotAtBoardingArea")
    
    print("--- STARTING ONTOLOGY QUERY BENCHMARK ---")
    
    print("Warming up JIT and Caches (500 runs)...")
    for _ in range(500):
        time_query()
        
    iterations = 10000
    print(f"Executing {iterations} measurement runs...")
    
    latencies = []
    for i in range(iterations):
        latencies.append(time_query())
    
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