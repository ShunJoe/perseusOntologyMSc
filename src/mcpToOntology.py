# src/mcpToOntology.py
from src import config
from src import perseusCore
from src import pkiVerifier

# --- FUNCTIONS ---
def execute_zero_trust_request(cert_path, action_uri, resource_uri):
    """Authtenticates a certificate, maps it's MRN to a Perseus URI, and evaluates policy access."""
    identity = pkiVerifier.extract_mrn_from_cert(cert_path)
    
    if not identity:
        return False
        
    safe_identity = identity.lower()
    
    if safe_identity in config.IDENTITY_MAPPER:
        subject_uri = config.IDENTITY_MAPPER[safe_identity]
    else:
        return False
        
    # Build and execute the SPARQL query
    query_string = perseusCore.build_query(subject_uri, action_uri, resource_uri)
    is_granted = perseusCore.execute_ask_query(query_string)
        
    if is_granted:
        return True
    else:
        return False