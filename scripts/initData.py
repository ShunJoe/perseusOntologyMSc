# scripts/initData.py
from SPARQLWrapper import SPARQLWrapper, POST

# --- DEFINITIONS ---
FUSEKI_UPDATE_URL = "http://localhost:3030/perseus/update"

# --- FUNCTIONS ---
def initialize_data():
    sparql = SPARQLWrapper(FUSEKI_UPDATE_URL)
    sparql.setMethod(POST)
    
    query = """
    PREFIX rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#>
    PREFIX owl: <http://www.w3.org/2002/07/owl#>
    PREFIX odrl: <http://www.w3.org/ns/odrl/2/>
    PREFIX perseus: <http://www.semanticweb.org/philipshun/perseus-ontology#>
    PREFIX ex: <http://example.org/data#>

    INSERT DATA {
        # --- CONTEXT 1: The Target Visit ---
        ex:Visit_123 rdf:type perseus:PortCall .

        # --- CONTEXT 2: The Other Visit (Jane's Ship) ---
        ex:Visit_456 rdf:type perseus:PortCall . 

        # --- ACTORS ---
        
        # Pilot John (123)
        ex:Pilot_John rdf:type perseus:Pilot ;
                        perseus:isAssignedTo ex:Visit_123 .

        # Pilot Jane (456)
        # She is a valid, active pilot, just not for this ship.
        ex:Pilot_Jane rdf:type perseus:Pilot ;
                        perseus:isAssignedTo ex:Visit_456 .

        # Authority Alice (123)
        ex:Authority_Alice rdf:type perseus:PortAuthority ;
                            perseus:isAssignedTo ex:Visit_123 .

        # Agent Adam (123)
        ex:Agent_Adam rdf:type perseus:ShipAgent ;
                        perseus:isAssignedTo ex:Visit_123 .

        # Terminal Bob (123)
        ex:Terminal_Bob rdf:type perseus:TerminalOperator ;
                        perseus:isAssignedTo ex:Visit_123 .

        # Rogue Eve (123)
        ex:Terminal_Eve rdf:type perseus:TerminalOperator ;
                        perseus:isAssignedTo ex:Visit_123 .

        # --- RESOURCES (All belong to Visit 123) ---
        ex:Route_Plan_A rdf:type perseus:VesselRoutePlan ; perseus:concernsPortCall ex:Visit_123 .
        ex:Schedule_C   rdf:type perseus:BerthSchedule ;   perseus:concernsPortCall ex:Visit_123 .
        ex:Manifest_B   rdf:type perseus:CargoManifest ;   perseus:concernsPortCall ex:Visit_123 .
    }
    """

    sparql.setQuery(query)

    try:
        print("Connecting to server to insert initialization data...")
        sparql.query()
        print("Initialization data inserted successfully.")
    except Exception as e:
        print(f"Error inserting initialization data: {e}")

# --- MAIN ---
if __name__ == "__main__":
    initialize_data()