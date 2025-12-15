import time
from SPARQLWrapper import SPARQLWrapper, JSON, POST

# ==========================================
# 1. CONFIGURATION
# ==========================================
FUSEKI_QUERY_URL  = "http://localhost:3030/perseus/query"
FUSEKI_UPDATE_URL = "http://localhost:3030/perseus/update"

PREFIXES = """
    PREFIX rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#>
    PREFIX owl: <http://www.w3.org/2002/07/owl#>
    PREFIX odrl: <http://www.w3.org/ns/odrl/2/>
    PREFIX perseus: <http://www.semanticweb.org/philipshun/ontologies/2025/10/perseus-ontology#>
    PREFIX ex: <http://example.org/data#>
"""

# ==========================================
# 2. DEFINITIONS
# ==========================================

# Standard Action (The 'A' in the tuple)
ACTION_READ = "http://www.w3.org/ns/odrl/2/read"

states = [
    "ArrivalPortArea",
    "PilotAtBoardingArea",
    "BerthingCommenced",
    "PortVisit",
    "CargoOperationsCommenced",
    "Departure"
]

visit_uri = "http://example.org/data#Visit_123"

# The Test Suite: Tuple <Subject, Action, Object>
test_cases = [
    # 1. Pilot John
    {"name": "Pilot John", "sub": "http://example.org/data#Pilot_John",      "act": ACTION_READ, "obj": "http://example.org/data#Route_Plan_A", "obj_name": "RoutePlan"},
    
    # 2. Pilot Jane (Scope Fail)
    {"name": "Pilot Jane", "sub": "http://example.org/data#Pilot_Jane",      "act": ACTION_READ, "obj": "http://example.org/data#Route_Plan_A", "obj_name": "RoutePlan"},
    
    # 3. Auth Alice
    {"name": "Auth Alice", "sub": "http://example.org/data#Authority_Alice", "act": ACTION_READ, "obj": "http://example.org/data#Schedule_C",   "obj_name": "Schedule "},
    
    # 4. Agent Adam
    {"name": "Agent Adam", "sub": "http://example.org/data#Agent_Adam",      "act": ACTION_READ, "obj": "http://example.org/data#Schedule_C",   "obj_name": "Schedule "},
    
    # 5. Term Bob
    {"name": "Term Bob  ", "sub": "http://example.org/data#Terminal_Bob",    "act": ACTION_READ, "obj": "http://example.org/data#Manifest_B",   "obj_name": "Manifest "},
    
    # 6. Rogue Eve (Policy Fail)
    {"name": "Rogue Eve ", "sub": "http://example.org/data#Terminal_Eve",    "act": ACTION_READ, "obj": "http://example.org/data#Route_Plan_A", "obj_name": "RoutePlan"}
]

# ==========================================
# 3. FUNCTIONS
# ==========================================

def update_state(port_call, new_state):
    sparql = SPARQLWrapper(FUSEKI_UPDATE_URL)
    sparql.setMethod(POST)
    query = f"""
    {PREFIXES}
    DELETE {{ <{port_call}> perseus:hasState ?oldState . }}
    INSERT {{ <{port_call}> perseus:hasState perseus:{new_state} . }}
    WHERE  {{ OPTIONAL {{ <{port_call}> perseus:hasState ?oldState . }} }}
    """
    sparql.setQuery(query)
    sparql.query()

def check_access(subject_uri, action_uri, object_uri):
    """
    Validates request tuple <Subject, Action, Object> against the Ontology.
    """
    sparql = SPARQLWrapper(FUSEKI_QUERY_URL)
    query = f"""
    {PREFIXES}
    ASK {{
        # --- 1. TYPE RESOLUTION ---
        <{subject_uri}> rdf:type ?userClass .
        <{object_uri}> rdf:type ?resourceClass .
        
        # --- 2. CONTEXT RESOLUTION ---
        <{object_uri}> perseus:concernsPortCall ?portCall .
        
        # --- 3. SCOPE VERIFICATION ---
        <{subject_uri}> perseus:isAssignedTo ?portCall . 

        # --- 4. STATE RETRIEVAL ---
        ?portCall perseus:hasState ?currentState .

        # --- 5. POLICY DISCOVERY ---
        ?perm rdf:type ?permType . 
        ?permType owl:intersectionOf ?list .
        
        # 5a. Match Assignee (Subject)
        ?list rdf:rest*/rdf:first ?r1 .
        ?r1 owl:onProperty odrl:assignee ; owl:someValuesFrom ?userClass .

        # 5b. Match Target (Object)
        ?list rdf:rest*/rdf:first ?r2 .
        ?r2 owl:onProperty odrl:target ; owl:someValuesFrom ?resourceClass .

        # 5c. Match Action (NEW STEP)
        ?list rdf:rest*/rdf:first ?r3 .
        ?r3 owl:onProperty odrl:action ; owl:hasValue <{action_uri}> .

        # 5d. Retrieve Constraint
        ?list rdf:rest*/rdf:first ?r4 .
        ?r4 owl:onProperty odrl:constraint ; owl:hasValue ?constraint .

        # --- 6. CONSTRAINT VALIDATION ---
        ?constraint perseus:requiresState ?requiredState .
        FILTER (?currentState = ?requiredState)
    }}
    """
    sparql.setQuery(query)
    sparql.setReturnFormat(JSON)
    try:
        return sparql.query().convert()["boolean"]
    except Exception as e:
        print(f"Error: {e}")
        return False

# ==========================================
# 4. MAIN LOOP
# ==========================================
if __name__ == "__main__":
    print(f"\n{'CURRENT STATE':<25} | {'ACTOR':<12} | {'RESOURCE':<10} | ACCESS")
    print("=" * 65)

    for state in states:
        update_state(visit_uri, state)
        
        for case in test_cases:
            # Pass the full tuple (Subject, Action, Object)
            has_access = check_access(case["sub"], case["act"], case["obj"])
            
            if has_access:
                status = "GRANTED"
            else:
                status = "DENIED"
            
            print(f"{state:<25} | {case['name']} | {case['obj_name']} | {status}")
        
        print("-" * 65)