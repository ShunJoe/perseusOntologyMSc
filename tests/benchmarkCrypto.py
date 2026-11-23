import time
import statistics
from src import config
from src.pkiVerifier import extract_mrn_from_cert

# --- DEFINITIONS ---
TEST_SUBJECT_CERT = "certificates/pilotJohn/Certificate_urn_mrn_mcp_entity_mcc_ku_pilotjohn.pem"

# --- FUNCTIONS ---
def time_crypto():
    """Executes the certificate verification and MRN extraction, returning the elapsed execution latency."""
    start_time = time.perf_counter()
    extract_mrn_from_cert(TEST_SUBJECT_CERT)
    end_time = time.perf_counter()

    return (end_time - start_time) * 1000

# --- MAIN EXECUTION ---
if __name__ == "__main__":    
    print("--- STARTING CERTIFICATE VERIFICATION BENCHMARK ---")
    
    print("Warming up JIT and Caches (500 runs)...")
    for _ in range(500):
        time_crypto()
        
    iterations = 10000
    print(f"Executing {iterations} measurement runs...")
    
    latencies = []
    for i in range(iterations):
        latencies.append(time_crypto())
    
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