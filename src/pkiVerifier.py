# src/pkiVerifier.py
from datetime import datetime, timezone
from cryptography import x509
from src import config

# --- INITIALISATION ---
def _load_trusted_ca(ca_path):
    "Loads and parses the trusted MIR CA certificate from a PEM file."
    with open(ca_path, "rb") as ca_file:
        return x509.load_pem_x509_certificate(ca_file.read())

TRUSTED_CA_CERT = _load_trusted_ca(config.TRUSTED_CA_CERT_PATH)

# --- FUNCTIONS ---
def extract_mrn_from_cert(cert_path):
    """Verifies the certificate against the trusted CA and extracts it's MRN"""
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
