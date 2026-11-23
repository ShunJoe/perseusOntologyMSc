# tests/testCrypto.py
from src import config
from src import pkiVerifier

# --- DEFINITIONS ---
TEST_CASES = [
    {"name": "Pilot John", "cert": "certificates/pilotJohn/Certificate_urn_mrn_mcp_entity_mcc_ku_pilotjohn.pem"},
    {"name": "Pilot Jane", "cert": "certificates/pilotJane/Certificate_urn_mrn_mcp_entity_mcc_ku_pilotjane.pem"},
    {"name": "Auth Alice", "cert": "certificates/authorityAlice/Certificate_urn_mrn_mcp_entity_mcc_ku_authorityalice.pem"},
    {"name": "Agent Adam", "cert": "certificates/agentAdam/Certificate_urn_mrn_mcp_entity_mcc_ku_agentadam.pem"},
    {"name": "Term Bob  ", "cert": "certificates/terminalBob/Certificate_urn_mrn_mcp_entity_mcc_ku_terminalbob.pem"},
    {"name": "Rogue Eve ", "cert": "certificates/rogueEve/Certificate_urn_mrn_mcp_entity_mcc_ku_rogueeve.pem"},
    {"name": "Fake John ", "cert": "certificates/fakeJohn/fake_pilot.pem"},
    {"name": "Tamp. John", "cert": "certificates/tamperedJohn/Certificate_urn_mrn_mcp_entity_mcc_ku_pilotjohn.pem"},
    {"name": "NoCer John", "cert": "certificates/missing/missing_cert.pem"}
]

# --- MAIN EXECUTION ---
if __name__ == "__main__":
    print("-" * 47)
    print(f"| {'ACTOR':<10} | {'STATUS':<10} | {'MAPPED URI':<15} |")
    print("-" * 47)

    for case in TEST_CASES:
        try:
            mrn = pkiVerifier.extract_mrn_from_cert(case["cert"])
            mapped_uri = config.IDENTITY_MAPPER.get(mrn.lower())

            if mapped_uri:
                short_uri = mapped_uri.split("#")[-1]
                print(f"| {case['name']:<10} | {'VALID':<10} | {short_uri:<15} |")
            else:
                print(f"| {case['name']:<10} | {'UNMAPPED':<10} | {'N/A':<15} |")

        except FileNotFoundError:
            print(f"| {case['name']:<10} | {'MISSING':<10} | {'N/A':<15} |")
        except Exception:
            print(f"| {case['name']:<10} | {'403_REJECT':<10} | {'N/A':<15} |")

    print("-" * 47)