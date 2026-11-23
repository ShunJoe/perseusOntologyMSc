# tests/testGateway.py
from src.mcpToOntology import execute_zero_trust_request
import tests.changeState as stateChanger

# --- DEFINITIONS ---
ACTION_READ = "http://www.w3.org/ns/odrl/2/read"
VISIT_URI = "http://example.org/data#Visit_123"

STATES = [
    "ArrivalPortArea",
    "PilotAtBoardingArea",
    "BerthingCommenced",
    "PortVisit",
    "CargoOperationsCommenced",
    "Departure"
]

TEST_CASES = [
    {
        "name": "Pilot John", 
        "cert": "certificates/pilotJohn/Certificate_urn_mrn_mcp_entity_mcc_ku_pilotjohn.pem",
        "act": ACTION_READ, 
        "obj": "http://example.org/data#Route_Plan_A", 
        "obj_name": "RoutePlan"
    },
    {
        "name": "Pilot Jane", 
        "cert": "certificates/pilotJane/Certificate_urn_mrn_mcp_entity_mcc_ku_pilotjane.pem",
        "act": ACTION_READ, 
        "obj": "http://example.org/data#Route_Plan_A", 
        "obj_name": "RoutePlan"
    },
    {
        "name": "Auth Alice", 
        "cert": "certificates/authorityAlice/Certificate_urn_mrn_mcp_entity_mcc_ku_authorityalice.pem",
        "act": ACTION_READ, 
        "obj": "http://example.org/data#Schedule_C",   
        "obj_name": "Schedule "
    },
    {
        "name": "Agent Adam", 
        "cert": "certificates/agentAdam/Certificate_urn_mrn_mcp_entity_mcc_ku_agentadam.pem",
        "act": ACTION_READ, 
        "obj": "http://example.org/data#Schedule_C",   
        "obj_name": "Schedule "
    },
    {
        "name": "Term Bob  ", 
        "cert": "certificates/terminalBob/Certificate_urn_mrn_mcp_entity_mcc_ku_terminalbob.pem",
        "act": ACTION_READ, 
        "obj": "http://example.org/data#Manifest_B",   
        "obj_name": "Manifest "
    },
    {
        "name": "Rogue Eve ", 
        "cert": "certificates/rogueEve/Certificate_urn_mrn_mcp_entity_mcc_ku_rogueeve.pem",
        "act": ACTION_READ, 
        "obj": "http://example.org/data#Route_Plan_A", 
        "obj_name": "RoutePlan"
    },
    {
        "name": "Fake John ", 
        "cert": "certificates/fakeJohn/fake_pilot.pem",
        "act": ACTION_READ, 
        "obj": "http://example.org/data#Route_Plan_A", 
        "obj_name": "RoutePlan"
    },
    {
        "name": "Tamp. John", 
        "cert": "certificates/tamperedJohn/Certificate_urn_mrn_mcp_entity_mcc_ku_pilotjohn.pem",
        "act": ACTION_READ, 
        "obj": "http://example.org/data#Route_Plan_A", 
        "obj_name": "RoutePlan"
    },
    {
        "name": "NoCer John",
        "cert": "certificates/missing/missing_cert.pem",
        "act": ACTION_READ,
        "obj": "http://example.org/data#Route_Plan_A",
        "obj_name": "RoutePlan"
    }
]

# --- MAIN EXECUTION ---
if __name__ == "__main__":
    print("-" * 39)
    print(f"| {'ACTOR':<10} | {'RESOURCE':<9} | {'DECISION':<10} |")
    print("-" * 39)

    for state in STATES:
        stateChanger.update_state(VISIT_URI, state)
        
        print(f"| STATE: {state:<29}|")
        print("-" * 39)
        
        for case in TEST_CASES:
            try:
                is_granted = execute_zero_trust_request(
                    case["cert"], 
                    case["act"], 
                    case["obj"]
                )
                
                status = "GRANTED" if is_granted else "DENIED"
                print(f"| {case['name']:<10} | {case['obj_name']:<9} | {status:<10} |")
                
            except FileNotFoundError:
                print(f"| {case['name']:<10} | {case['obj_name']:<9} | {'NO_CERT':<10} |")
            except Exception as e:
                print(f"| {case['name']:<10} | {case['obj_name']:<9} | {'403_REJECT':<10} |")
                
        print("-" * 39)