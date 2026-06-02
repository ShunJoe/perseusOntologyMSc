# tests/changeState.py
from SPARQLWrapper import SPARQLWrapper, POST
from src import config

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

# --- FUNCTIONS ---
def update_state(port_call, new_state):
    sparql = SPARQLWrapper(config.FUSEKI_UPDATE_URL)
    sparql.setMethod(POST)
    query = f"""
    {config.PREFIXES}
    DELETE {{ <{port_call}> perseus:hasState ?oldState . }}
    INSERT {{ <{port_call}> perseus:hasState perseus:{new_state} . }}
    WHERE  {{ OPTIONAL {{ <{port_call}> perseus:hasState ?oldState . }} }}
    """
    sparql.setQuery(query)
    sparql.query()

# --- MAIN LOOP ---
if __name__ == "__main__":
    state = input("Enter new state: ")
    update_state(visit_uri, state)
    print(f"| State is now: {state:<26}|")