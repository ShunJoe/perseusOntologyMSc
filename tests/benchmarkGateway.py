# tests/benchmarkGatewayTest.py
import time
import statistics
from src.mcpToOntology import execute_zero_trust_request
import tests.changeState as stateChanger

# --- DEFINITIONS ---
TEST_SUBJECT_CERT = "certificates/pilotJohn/Certificate_urn_mrn_mcp_entity_mcc_ku_pilotjohn.pem"
TEST_RESOURCE = "http://example.org/data#Route_Plan_A"
TEST_ACTION = "http://www.w3.org/ns/odrl/2/read"
VISIT_URI = "http://example.org/data#Visit_123"

# --- FUNCTIONS ---
def time_pipeline():
    """Executes the full Zero-Trust pipeline, returning the elapsed execution latency."""
    start_time = time.perf_counter()
    execute_zero_trust_request(TEST_SUBJECT_CERT, TEST_ACTION, TEST_RESOURCE)
    end_time = time.perf_counter()

    return (end_time - start_time) * 1000

# --- MAIN EXECUTION ---
if __name__ == "__main__":
    stateChanger.update_state(VISIT_URI, "PilotAtBoardingArea")

    print("--- STARTING ZERO-TRUST GATEWAY BENCHMARK ---")
    
    print("Warming up JIT and Caches (500 runs)...")
    for _ in range(500):
        time_pipeline()
        
    iterations = 10000
    print(f"Executing {iterations} measurement runs...")
    
    latencies = []
    for i in range(iterations):
        latencies.append(time_pipeline())
    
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