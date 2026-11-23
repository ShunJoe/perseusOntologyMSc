# tests/testOntology.py
from src import perseusCore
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
    {"name": "Pilot John", "sub": "http://example.org/data#Pilot_John",      "act": ACTION_READ, "obj": "http://example.org/data#Route_Plan_A", "obj_name": "RoutePlan"},
    {"name": "Pilot Jane", "sub": "http://example.org/data#Pilot_Jane",      "act": ACTION_READ, "obj": "http://example.org/data#Route_Plan_A", "obj_name": "RoutePlan"},
    {"name": "Auth Alice", "sub": "http://example.org/data#Authority_Alice", "act": ACTION_READ, "obj": "http://example.org/data#Schedule_C",   "obj_name": "Schedule "},
    {"name": "Agent Adam", "sub": "http://example.org/data#Agent_Adam",      "act": ACTION_READ, "obj": "http://example.org/data#Schedule_C",   "obj_name": "Schedule "},
    {"name": "Term Bob  ", "sub": "http://example.org/data#Terminal_Bob",    "act": ACTION_READ, "obj": "http://example.org/data#Manifest_B",   "obj_name": "Manifest "},
    {"name": "Rogue Eve ", "sub": "http://example.org/data#Terminal_Eve",    "act": ACTION_READ, "obj": "http://example.org/data#Route_Plan_A", "obj_name": "RoutePlan"}
]

# --- FUNCTIONS ---
def check_access(sub, act, obj):
    """Executes a baseline semantic reasoning check without cryptographic verification."""
    query_string = perseusCore.build_query(sub, act, obj)
    try:
        return perseusCore.execute_ask_query(query_string)
    except Exception as e:
        print(f"Error: {e}")
        return False

# --- MAIN EXECUTION ---
if __name__ == "__main__":
    print("-" * 39)
    print(f"| {'ACTOR':<10} | {'RESOURCE':<9} | {'ACCESS':<10} |")
    print("-" * 39)
    for state in STATES:
        stateChanger.update_state(VISIT_URI, state)
        print(f"| STATE: {state:<29}|")
        print("-" * 39)
        for case in TEST_CASES:
            has_access = check_access(case["sub"], case["act"], case["obj"])
            status = "GRANTED" if has_access else "DENIED"
            print(f"| {case['name']:<10} | {case['obj_name']:<9} | {status:<10} |")
        print("-" * 39)