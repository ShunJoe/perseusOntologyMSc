import requests

# --- CONFIGURATION ---
MIR_BASE_URL = "https://api.maritimeconnectivity.net"

ORG_MRN = "urn:mrn:mcp:org:mcc:ku"
DEVICE_MRN = "urn:mrn:mcp:entity:mcc:ku:pilotjohn"

def verify_identity_via_mir():
    print(f"Initiating mTLS connection to MCP Identity Registry for: {DEVICE_MRN}")
    
    # We query the Identity Registry for our own device profile to prove authentication
    api_endpoint = f"{MIR_BASE_URL}/x509/api/org/{ORG_MRN}/entity/{DEVICE_MRN}"
    
    # Point to the X.509 certificates in your directory
    cert_path = "../perseusOntologyMSc/Certificates/pilotJohn/Certificate_urn_mrn_mcp_entity_mcc_ku_pilotjohn.pem"
    key_path = "../perseusOntologyMSc/Certificates/pilotJohn/PrivateKey_urn_mrn_mcp_entity_mcc_ku_pilotjohn.pem"
    
    try:
        # The 'cert' parameter forces Python to present your certificate to the MCP server
        # If the certificate is revoked, expired, or faked, the connection is instantly killed.
        response = requests.get(
            api_endpoint, 
            cert=(cert_path, key_path)
        )
        
        if response.status_code == 200:
            device_data = response.json()
            print("\nSECURE CONNECTION ESTABLISHED! Identity Verified by MCP.")
            print("-" * 50)
            print(f"Verified Entity MRN:  {device_data.get('mrn')}")
            print(f"Verified Entity Name: {device_data.get('name')}")
            print(f"Permissions/Roles:    {device_data.get('permissions', 'No explicit permissions in MIR profile')}")
            print("-" * 50)
            
            # This is the exact string you will now pass to your SPARQL Engine!
            return device_data.get('mrn')
            
        else:
            print(f"\nAUTHENTICATION REJECTED BY MCP")
            print(f"Status Code: {response.status_code}")
            print(f"Response: {response.text}")
            return None
            
    except requests.exceptions.SSLError as e:
        print("\nSSL/TLS HANDSHAKE FAILED: Certificate invalid or unauthorized.")
        print(str(e))
        return None

if __name__ == "__main__":
    verified_mrn = verify_identity_via_mir()
    if verified_mrn:
        print(f"\nProceeding to Semantic Enforcement Engine with guaranteed identity: <{verified_mrn}>")
        # Here is where you would trigger your perseusCore.py SPARQL logic!