# PERSEUS Ontology & Zero-Trust Gateway

This repository implements a Context-Aware Data-Permission Ontology for the PERSEUS Maritime Connectivity Platform.

## Project Architecture

The repository has been structured into Python modules:

```text
perseusOntologyMSc/
│
├── certificates/               # X.509 mTLS certificates and trusted MIR CA cert
├── docs/                       # Reference documentation (e.g., mrn.md)
├── ontology/                   # Core RDF/XML ontology files (T-Box)
│
├── scripts/
│   └── initData.py             # Database initialisation (A-Box instances)
│
├── src/                        # Core Application Logic
│   ├── config.py               # Centralised configuration, URLs, CA path, and MRN mapping
│   ├── mcpToOntology.py        # Zero-Trust Gateway orcestrator and MRN-to-URI mapping
│   ├── pkiVerifier.py          # X.509 signature validation and MRN extraction
│   └── perseusCore.py          # Singleton Fueski client, SPARQL ASK builder, and executor
│
└── tests/                      # Execution & Verification Suites
    ├── testOntology.py         # Baseline semantic reasoning engine tests
    ├── testCrypto.py           # Offline X.509 certificate and identity mapping checks
    ├── testGateway.py          # End-to-end Zero-Trust gateway evaluation
    ├── benchmarkOntology.py    # Core SPARQL reasoning latency benchmark
    ├── benchmarkCrypto.py      # PKI verification and mapping latency benchmark
    ├── benchmarkGateway.py     # End-to-end Zero-Trust pipeline latency benchmark
    └── changeState.py          # Manual context/state injection
```

## Prerequisites

Before running the system, make sure you have the following installed:

1. Java 17 or later
    - Required to run Apache Jena Fuseki.
    - Developed on Java 17.0.12
2. Python 3.7 or later
    - Required to run the ontology prototype.
    - Developed on Python 3.12.0

## Setting up Apache Jena Fuseki

1. Download and Install
    1. Visit the official download page [https://jena.apache.org/download/](https://jena.apache.org/download/).
    2. Scroll down to the *Apache Jena Binary Distributions* section.
    3. Download the Apache Jena Fuseki distribution `apache-jena-fuseki-5.6.0.zip` or `apache-jena-fuseki-5.6.0.tar.gz`.
    4. Extract the archive to a convenient location on your computer.
2. Start the Server
    1. Open your command line.
    2. Navigate to the extracted Apache Jena Fuseki directory.
    3. Run the server:
        - Windows: run `./fuseki-server.bat` (or double click `fuseki-server.bat`)
        - Mac/Linus: run `./fuseki-server`.
    4. You should see logs indicating the server has started on port 3030.
    5. Open your web browser and go to: [localhost:3030](localhost:3030).
3. Create a dataset
    1. In the Fuseki web interface, click the *manage datasets* tab (or the *Manage* button).
    2. Click *add new dataset*.
    3. Dataset Name: Enter `/perseus` (Note: must match src/config.py).
    4. Dataset Type: Select *Persistent (TDB2)*.
    5. Click *create dataset*.
4. Load the Ontology (T-Box)
    1. Click on the *Existing Datasets* tab (or *Dataset* button) find `/perseus` and click the *add data* button.
    2. Upload both `ODRL22.rdf` and `perseusOntology.rdf` located in the `ontology/` folder.

## Setting up the Python Client

Install dependencies

1. Open your terminal in the root `perseusOntologyMSc/` directory.
2. Install the required dependencies:

```bash
pip install SPARQLWrapper cryptography
```

## Initialise the Knowledge Graph

Before running any tests, you must populate the database with the A-Box (instances of Actors, Port Calls, and Resources).

1. Ensure Fuseki is running
2. Run the initialisation script:

    ```bash
    python -m scripts.initData
    ```

Expected output:

```bash
Connecting to server to insert initialisation data...
Initialisation data inserted successfully.
```

*You only need to run this once. If you restart Fuseki (with persistent TDB2), the data remains. To reset the data, you can delete and recreate the dataset in Fuseki, then run this script again.*

## Running the Verification Tools

*Note: All commands must be executed from the root `perseusOntologyMSc/` directory using the `-m` flag to ensure modules import correctly.*

### 1. Baseline Ontology

Tests the semantic reasoning engine against all actors and states using static URIs.

```bash
python -m tests.testOntology
```

Expected Output: You will see a console printout of the Access Matrix, showing GRANTED or DENIED for each actor in every state (ArrivalPortArea, PilotAtBoardingArea, etc.).

### 2. Cryptographic and Identity Checks

Validates X.509 certificate signature and validity checks, MRN extraction, and `IDENTITY_MAPPER` without querying Fuseki.

```bash
python -m tests.testCrypto
```

Expected Output: You will see a console printout of certificate verification and MRN mapping results across test profiles, showing valid certificates mapped to actor URIS, and invalid/forged/tampered certificates rejected (`403_REJECT`), and missing certificates reported as `NO_CERT` without querying Fuseki.

### 3. End-to-End Zero-Trust Gateway

Tests the end-to-end architecture by passing physical X.509 certificates through the Python gateway to extract the cryptographic identity before semantic evaluation.

```bash
python -m tests.testGateway
```

Expected Behaviour:
    - `GRANTED`: Actor has a valid certificate AND contextually relevant ODRL permissions for the current state.
    - `DENIED`: Actor has a valid certificate, but lacks operational relevance (e.g., wrong port call state or lateral movement attempt). Blocked at the application layer.
    - `403_REJECT`: Actor presents a forged or tampered certificate. Blocked immediately at the network edge.
    - `NO_CERT`: Actor does not present a certificate. Blocked immediately at the network edge.

### 4. The Performance Benchmark

Runs repeated iterations to measure latency across each layer; three benchmarks are provided:

```bash
python -m tests.benchmarkOntology
```

Measures the execution speed of constructing and executing SPARQL `ASK` queries against Fuseki.

```bash
python -m tests.benchmarkCrypto
```

Measures the execution speed of X.509 certificate verification, MRN extraction, and `IDENTITY_MAPPER` resolution.

```bash
python -m tests.benchmarkGateway
```

Measures the execution speed across the full Zero-Trust gateway pipeline from certificate verification through SPARQL evaluation.

### 4. Manual Context Injection

Allows you to manually change the operational state of the port call in real time.

```bash
python -m tests.changeState
```
