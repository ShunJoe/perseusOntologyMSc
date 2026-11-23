# src/perseusCore.py
from SPARQLWrapper import SPARQLWrapper, JSON, POST
from src import config

# --- INITIALISATION ---
query_client = SPARQLWrapper(config.FUSEKI_QUERY_URL)
query_client.setReturnFormat(JSON)

update_client = SPARQLWrapper(config.FUSEKI_UPDATE_URL)
update_client.setMethod(POST)

# --- FUNCTIONS ---
def build_query(subject_uri, action_uri, object_uri):
    """Constructs the Context-Aware Zero-Trust SPARQL query."""
    return f"""
    {config.PREFIXES}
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

def execute_ask_query(query_string):
    """Executes the ASK query against Fuseki using the singleton client."""
    query_client.setQuery(query_string)
    return query_client.query().convert().get("boolean", False)