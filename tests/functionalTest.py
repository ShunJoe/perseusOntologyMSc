# tests/functionalTest.py
from src import perseusCore
import tests.changeState as stateChanger

# --- DEFINITIONS ---
ACTION_READ = "http://www.w3.org/ns/odrl/2/read"
visit_uri = "http://example.org/data#Visit_123"

states = [
    "ArrivalPortArea",
    "PilotAtBoardingArea",
    "BerthingCommenced",
    "PortVisit",
    "CargoOperationsCommenced",
    "Departure"
]

test_cases = [
    {"name": "Pilot John", "sub": "http://example.org/data#Pilot_John",      "act": ACTION_READ, "obj": "http://example.org/data#Route_Plan_A", "obj_name": "RoutePlan"},
    {"name": "Pilot Jane", "sub": "http://example.org/data#Pilot_Jane",      "act": ACTION_READ, "obj": "http://example.org/data#Route_Plan_A", "obj_name": "RoutePlan"},
    {"name": "Auth Alice", "sub": "http://example.org/data#Authority_Alice", "act": ACTION_READ, "obj": "http://example.org/data#Schedule_C",   "obj_name": "Schedule "},
    {"name": "Agent Adam", "sub": "http://example.org/data#Agent_Adam",      "act": ACTION_READ, "obj": "http://example.org/data#Schedule_C",   "obj_name": "Schedule "},
    {"name": "Term Bob  ", "sub": "http://example.org/data#Terminal_Bob",    "act": ACTION_READ, "obj": "http://example.org/data#Manifest_B",   "obj_name": "Manifest "},
    {"name": "Rogue Eve ", "sub": "http://example.org/data#Terminal_Eve",    "act": ACTION_READ, "obj": "http://example.org/data#Route_Plan_A", "obj_name": "RoutePlan"}
]

# --- FUNCTIONS ---
def check_access(sub, act, obj):
    query_string = perseusCore.build_query(sub, act, obj)
    try:
        return perseusCore.execute_ask_query(query_string)
    except Exception as e:
        print(f"Error: {e}")
        return False

# --- MAIN LOOP ---
if __name__ == "__main__":
    print("-" * 36)
    print(f"| {'ACTOR':<10} | {'RESOURCE':<9} | ACCESS  |")
    print("-" * 36)
    for state in states:
        stateChanger.update_state(visit_uri, state)
        print(f"| STATE: {state:<26}|")
        print("-" * 36)
        for case in test_cases:
            has_access = check_access(case["sub"], case["act"], case["obj"])
            status = "GRANTED" if has_access else "DENIED"
            print(f"| {case['name']} | {case['obj_name']} | {status:<7} |")
        print("-" * 36)