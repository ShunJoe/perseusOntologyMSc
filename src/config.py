# src/config.py

# --- DATABASE URLS ---
FUSEKI_QUERY_URL = "http://localhost:3030/perseus/query"
FUSEKI_UPDATE_URL = "http://localhost:3030/perseus/update"

# --- SEMANTIC NAMESPACES ---
PREFIXES = """
    PREFIX rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#>
    PREFIX owl: <http://www.w3.org/2002/07/owl#>
    PREFIX odrl: <http://www.w3.org/ns/odrl/2/>
    PREFIX perseus: <http://www.semanticweb.org/philipshun/perseus-ontology#>
    PREFIX ex: <http://example.org/data#>
"""

# --- IDENTITY MAPPING ---
# Maps the raw MCP certificate MRN to your strict A-Box URI
IDENTITY_MAPPER = {
    "pilotjohn": "http://example.org/data#Pilot_John",
    "pilotjane": "http://example.org/data#Pilot_Jane",
    "rogueeve": "http://example.org/data#Terminal_Eve",
    "terminalbob": "http://example.org/data#Terminal_Bob",
    "authorityalice": "http://example.org/data#Authority_Alice",
    "agentadam": "http://example.org/data#Agent_Adam"
}

# --- CRYPTOGRAPHIC CONFIGURATION ---
TRUSTED_CA_CERT_PATH = "certificates/Certificate_MIR.pem"