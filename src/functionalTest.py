from SPARQLWrapper import SPARQLWrapper, JSON, POST
import perseusCore as core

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

# The Test Suite: Tuple <Subject, Action, Object>
test_cases = [
    # 1. Pilot John
    {"name": "Pilot John", "sub": "http://example.org/data#Pilot_John",      "act": ACTION_READ, "obj": "http://example.org/data#Route_Plan_A", "obj_name": "RoutePlan"},
    # 2. Pilot Jane
    {"name": "Pilot Jane", "sub": "http://example.org/data#Pilot_Jane",      "act": ACTION_READ, "obj": "http://example.org/data#Route_Plan_A", "obj_name": "RoutePlan"},
    # 3. Auth Alice
    {"name": "Auth Alice", "sub": "http://example.org/data#Authority_Alice", "act": ACTION_READ, "obj": "http://example.org/data#Schedule_C",   "obj_name": "Schedule "},
    # 4. Agent Adam
    {"name": "Agent Adam", "sub": "http://example.org/data#Agent_Adam",      "act": ACTION_READ, "obj": "http://example.org/data#Schedule_C",   "obj_name": "Schedule "},
    # 5. Term Bob
    {"name": "Term Bob  ", "sub": "http://example.org/data#Terminal_Bob",    "act": ACTION_READ, "obj": "http://example.org/data#Manifest_B",   "obj_name": "Manifest "},
    # 6. Rogue Eve
    {"name": "Rogue Eve ", "sub": "http://example.org/data#Terminal_Eve",    "act": ACTION_READ, "obj": "http://example.org/data#Route_Plan_A", "obj_name": "RoutePlan"}
]

# --- FUNCTIONS ---
def update_state(port_call, new_state):
    sparql = SPARQLWrapper(core.FUSEKI_UPDATE_URL)
    sparql.setMethod(POST)
    query = f"""
    {core.PREFIXES}
    DELETE {{ <{port_call}> perseus:hasState ?oldState . }}
    INSERT {{ <{port_call}> perseus:hasState perseus:{new_state} . }}
    WHERE  {{ OPTIONAL {{ <{port_call}> perseus:hasState ?oldState . }} }}
    """
    sparql.setQuery(query)
    sparql.query()

def check_access(sub, act, obj):
    sparql = SPARQLWrapper(core.FUSEKI_QUERY_URL)
    sparql.setQuery(core.build_query(sub, act, obj))
    sparql.setReturnFormat(JSON)
    try:
        return sparql.query().convert()["boolean"]
    except Exception as e:
        print(f"Error: {e}")
        return False

# --- MAIN LOOP ---
if __name__ == "__main__":
    print("-" * 36)
    print(f"| {'ACTOR':<10} | {'RESOURCE':<9} | ACCESS  |")
    print("-" * 36)
    for state in states:
        update_state(visit_uri, state)
        print(f"| STATE: {state:<26}|")
        print("-" * 36)
        for case in test_cases:
            has_access = check_access(case["sub"], case["act"], case["obj"])
            if has_access:
                status = "GRANTED"
            else:
                status = "DENIED"
            print(f"| {case['name']} | {case['obj_name']} | {status:<7} |")
        print("-" * 36)