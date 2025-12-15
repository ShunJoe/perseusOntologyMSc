import time
import statistics
from SPARQLWrapper import SPARQLWrapper, JSON

# --- CONFIGURATION ---
FUSEKI_QUERY_URL = "http://localhost:3030/perseus/query"
PREFIXES = """
    PREFIX rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#>
    PREFIX owl: <http://www.w3.org/2002/07/owl#>
    PREFIX odrl: <http://www.w3.org/ns/odrl/2/>
    PREFIX my: <http://www.semanticweb.org/philipshun/ontologies/2025/10/perseus-ontology#>
    PREFIX ex: <http://example.org/data#>
"""

# --- DEFINITIONS ---

# Define a standard valid request (Pilot John -> Route Plan)
TEST_SUBJECT = "http://example.org/data#Pilot_John"
TEST_RESOURCE = "http://example.org/data#Route_Plan_A"
TEST_ACTION = "http://www.w3.org/ns/odrl/2/read"

# --- FUNCTIONS ---

def run_query():
    sparql = SPARQLWrapper(FUSEKI_QUERY_URL)
    query = f"""
    {PREFIXES}
    ASK {{
        <{TEST_SUBJECT}> rdf:type ?userClass .
        <{TEST_RESOURCE}> rdf:type ?resourceClass .
        <{TEST_RESOURCE}> my:concernsPortCall ?portCall .
        <{TEST_SUBJECT}> my:isAssignedTo ?portCall . 
        ?portCall my:hasState ?currentState .
        ?perm rdf:type ?permType . 
        ?permType owl:intersectionOf ?list .
        ?list rdf:rest*/rdf:first ?r1 . ?r1 owl:onProperty odrl:assignee ; owl:someValuesFrom ?userClass .
        ?list rdf:rest*/rdf:first ?r2 . ?r2 owl:onProperty odrl:target ; owl:someValuesFrom ?resourceClass .
        ?list rdf:rest*/rdf:first ?r3 . ?r3 owl:onProperty odrl:action ; owl:hasValue <{TEST_ACTION}> .
        ?list rdf:rest*/rdf:first ?r4 . ?r4 owl:onProperty odrl:constraint ; owl:hasValue ?constraint .
        ?constraint my:requiresState ?requiredState .
        FILTER (?currentState = ?requiredState)
    }}
    """
    sparql.setQuery(query)
    sparql.setReturnFormat(JSON)
    start_time = time.time()
    result = sparql.query()
    end_time = time.time()
    return (end_time - start_time) * 1000  # Convert to milliseconds

# --- MAIN LOOP ---
if __name__ == "__main__":
    print("--- STARTING PERFORMANCE BENCHMARK ---")
    print("Querying Apache Jena Fuseki Localhost...")
    
    # 1. Warm-up Phase (Fuseki caches data in memory)
    print("Warming up JIT and Caches (10 runs)...")
    for _ in range(10):
        run_query()
        
    # 2. Measurement Phase
    iterations = 10000
    print(f"Executing {iterations} measurement runs...")
    
    latencies = []
    for i in range(iterations):
        latencies.append(run_query())
        # Optional: slight sleep to simulate real traffic, 
        # or no sleep to test raw throughput
    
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