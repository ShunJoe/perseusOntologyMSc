# src/mcpToOntology.py
import time
from cryptography import x509
from cryptography.hazmat.backends import default_backend
from src import config
from src import perseusCore

# --- FUNCTIONS ---
def extract_mrn_from_cert(cert_path):
    """Extracts the Common Name (MRN) from a given X.509 certificate file."""
    with open(cert_path, "rb") as cert_file:
        cert_data = cert_file.read()
    cert = x509.load_pem_x509_certificate(cert_data, default_backend())
    
    for attribute in cert.subject:
        if attribute.oid == x509.NameOID.COMMON_NAME:
            return attribute.value
    return None

def execute_zero_trust_request(cert_path, action_uri, resource_uri):
    """
    1. Extracts PKI Identity.
    2. Maps to Semantic A-Box.
    3. Evaluates through Fuseki.
    """
    identity = extract_mrn_from_cert(cert_path)
    
    if not identity:
        print("Access Denied: Invalid certificate.")
        return False, 0.0
        
    safe_identity = identity.lower()
    
    if safe_identity in config.IDENTITY_MAPPER:
        subject_uri = config.IDENTITY_MAPPER[safe_identity]
    else:
        # print(f"ACCESS DENIED: Unrecognized MCP Identity <{identity}>")
        return False, 0.0
        
    # Build and execute using optimized core
    query_string = perseusCore.build_query(subject_uri, action_uri, resource_uri)
    
    start_time = time.time()
    is_granted = perseusCore.execute_ask_query(query_string)
    end_time = time.time()
    
    latency = (end_time - start_time) * 1000
    
    if is_granted:
        # print(f"ACCESS GRANTED (Latency: {latency:.2f} ms)")
        return True, latency
    else:
        # print(f"ACCESS DENIED (Latency: {latency:.2f} ms)")
        return False, latency