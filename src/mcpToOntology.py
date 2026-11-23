# src/mcpToOntology.py
from datetime import datetime, timezone
from cryptography import x509
from src import config
from src import perseusCore

# --- INITIALISATION ---
def _load_trusted_ca(ca_path):
    with open(ca_path, "rb") as ca_file:
        return x509.load_pem_x509_certificate(ca_file.read())

TRUSTED_CA_CERT = _load_trusted_ca(config.TRUSTED_CA_CERT_PATH)

# --- FUNCTIONS ---
def extract_mrn_from_cert(cert_path):
    """Extracts the Common Name (MRN) from a given X.509 certificate file."""
    with open(cert_path, "rb") as cert_file:
        cert_data = cert_file.read()
    cert = x509.load_pem_x509_certificate(cert_data)
    
    cert.verify_directly_issued_by(TRUSTED_CA_CERT)

    # Verify certificate validity period
    now = datetime.now(timezone.utc)
    if now < cert.not_valid_before_utc or now > cert.not_valid_after_utc:
        raise ValueError("Certificate is expired or not yet valid.")
    
    for attribute in cert.subject:
        if attribute.oid == x509.NameOID.COMMON_NAME:
            return attribute.value

    raise ValueError("Certificate missing Common Name (MRN).")

def execute_zero_trust_request(cert_path, action_uri, resource_uri):
    """
    1. Extracts PKI Identity.
    2. Maps to Semantic A-Box.
    3. Evaluates through Fuseki.
    """
    identity = extract_mrn_from_cert(cert_path)
    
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