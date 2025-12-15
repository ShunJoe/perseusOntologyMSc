from SPARQLWrapper import SPARQLWrapper

# --- CONFIGURATION ---
FUSEKI_QUERY_URL  = "http://localhost:3030/perseus/query"
FUSEKI_UPDATE_URL = "http://localhost:3030/perseus/update"
PREFIXES = """
    PREFIX rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#>
    PREFIX owl: <http://www.w3.org/2002/07/owl#>
    PREFIX odrl: <http://www.w3.org/ns/odrl/2/>
    PREFIX perseus: <http://www.semanticweb.org/philipshun/ontologies/2025/10/perseus-ontology#>
    PREFIX ex: <http://example.org/data#>
"""

# --- FUNCTIONS ---
def build_query(subject_uri, action_uri, object_uri):
    """
    Validates request tuple <Subject, Action, Object> against the Ontology.
    """
    return f"""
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

        # 5c. Match Action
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
