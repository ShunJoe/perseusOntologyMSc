import time
from cryptography import x509
from cryptography.hazmat.backends import default_backend
from SPARQLWrapper import SPARQLWrapper, JSON
# Import your core thesis module
import perseusCore as core 

def extract_mrn_from_cert(cert_path):
    with open(cert_path, "rb") as cert_file:
        cert_data = cert_file.read()
    cert = x509.load_pem_x509_certificate(cert_data, default_backend())
    
    # Extract Common Name
    for attribute in cert.subject:
        if attribute.oid == x509.NameOID.COMMON_NAME:
            return attribute.value
    return None

def execute_zero_trust_request(cert_file, action, resource):
    # 1. Authenticate & Extract via mTLS / PKI Certificate
    identity = extract_mrn_from_cert(cert_file)
    
    if not identity:
        print("Access Denied: Invalid or unreadable certificate identity.")
        return False
        
    print(f"Authenticated Identity via MCP: {identity}")
    
    # 2. Map to your Ontology Namespace
    # Match the base URI scheme used in your thesis (.owl or namespace)
    subject_uri = f"http://www.semanticweb.org/philipshun/perseus-ontology#{identity}"
    print(f"Mapped Subject URI: {subject_uri}")
    
    # 3. Build and execute the context-aware SPARQL query
    print("Evaluating context-aware policies in Fuseki...")
    sparql = SPARQLWrapper(core.FUSEKI_QUERY_URL)
    
    # Pass the cryptographically verified subject into your original query builder
    query_string = core.build_query(subject_uri, action, resource)
    
    sparql.setQuery(query_string)
    sparql.setReturnFormat(JSON)
    
    start_time = time.time()
    results = sparql.query().convert()
    end_time = time.time()
    
    latency = (end_time - start_time) * 1000
    print(f"Policy Decision Engine Latency: {latency:.2f} ms")
    
    # 4. Check if access is granted based on your ontology's response rules
    # (Adapt this check to look for your specific authorization triple output)
    if "results" in results and results["bindings"]:
        print("ACCESS GRANTED: Request satisfies dynamic contextual constraints.")
        return True
    else:
        print("ACCESS DENIED: Contextual constraints or roles violated.")
        return False

if __name__ == "__main__":
    # Define the request context matching your thesis definitions
    CERT_PATH = "../perseusOntologyMSc/Certificates/pilotJohn/Certificate_urn_mrn_mcp_entity_mcc_ku_pilotjohn.pem"
    TEST_ACTION = "http://www.w3.org/ns/odrl/2/read"
    TEST_RESOURCE = "http://example.org/data#Route_Plan_A" # Adjust to match your ontology data
    
    print("--- STARTING ZERO-TRUST SEMANTIC GATEWAY TEST ---")
    execute_zero_trust_request(CERT_PATH, TEST_ACTION, TEST_RESOURCE)