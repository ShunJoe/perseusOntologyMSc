# tests/zeroTrustTest.py
from src import config
from src.mcpToOntology import execute_zero_trust_request
import tests.changeState as stateChanger

# --- DEFINITIONS ---
ACTION_READ = "http://www.w3.org/ns/odrl/2/read"
VISIT_URI = "http://example.org/data#Visit_123"

# The sequence of operational port call states
STATES = [
    "ArrivalPortArea",
    "PilotAtBoardingArea",
    "BerthingCommenced",
    "PortVisit",
    "CargoOperationsCommenced",
    "Departure"
]

# Map your test cases to their specific certificate files and target resources
# Ensure the file paths correctly point to your certificates/ folder
TEST_CASES = [
    {
        "name": "Pilot John", 
        "cert": "certificates/pilotJohn/Certificate_urn_mrn_mcp_entity_mcc_ku_pilotjohn.pem",
        "act": ACTION_READ, 
        "obj": "http://example.org/data#Route_Plan_A", 
        "obj_name": "RoutePlan"
    },
    {
        "name": "Term Eve  ", 
        "cert": "certificates/rogueEve/Certificate_urn_mrn_mcp_entity_mcc_ku_rogueeve.pem",
        "act": ACTION_READ, 
        "obj": "http://example.org/data#Route_Plan_A", 
        "obj_name": "RoutePlan"
    }
    # Add your other 4 actors here following the same pattern!
]

if __name__ == "__main__":
    print("-" * 65)
    print(f"| {'ACTOR':<12} | {'RESOURCE':<12} | {'DECISION':<10} | {'LATENCY':<15} |")
    print("-" * 65)
    
    for state in STATES:
        # 1. Inject the real-time context into the Fuseki database
        stateChanger.update_state(VISIT_URI, state)
        
        print(f"| STATE: {state:<53}|")
        print("-" * 65)
        
        for case in TEST_CASES:
            # 2. Push the physical certificate through the gateway
            is_granted, latency = execute_zero_trust_request(
                case["cert"], 
                case["act"], 
                case["obj"]
            )
            
            status = "GRANTED" if is_granted else "DENIED"
            
            print(f"| {case['name']:<12} | {case['obj_name']:<12} | {status:<10} | {latency:.2f} ms{'':<8} |")
            
        print("-" * 65)