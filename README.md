# PERSEUS Ontology & Zero-Trust Gateway

This repository contains the implementation of a Context-Aware Data-Permission Ontology designed for the PERSEUS Maritime Connectivity Platform.

## Project Architecture

The repository has been structured into Python modules:

```text
perseusOntologyMSc/
│
├── certificates/               # X.509 mTLS certificates for test actors
├── docs/                       # Reference documentation (e.g., mrn.md)
├── ontology/                   # Core RDF/XML ontology files (T-Box)
│
├── scripts/
│   └── initData.py             # Database initialization (A-Box instances)
│
├── src/                        # Core Application Logic
│   ├── config.py               # Centralized configuration and URLs
│   ├── perseusCore.py          # Optimized SPARQL singleton and query builder
│   └── mcpToOntology.py        # Zero-Trust Cryptographic Gateway API
│
└── tests/                      # Execution & Verification Suites
    ├── benchmarkLegacyTest.py  # Core Engine Benchmark
    ├── benchmarkPipelineTest.py# Full Zero-Trust Pipeline Benchmark
    ├── changeState.py          # Manual context/state injection
    ├── functionalTest.py       # Baseline access matrix simulation
    └── zeroTrustTest.py        # End-to-end mTLS certificate verification
```

## Prerequisites

Before running the system make sure you have the following installed:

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
    1. Open you command line.
    2. Navigate to the extracted Apache Jena Fuseki directory.
    3. Run the server:
        - Windows: run `./fuseki-server.bat` (or double click `fuseki-server.bat`)
        - Mac/Linus: run `./fuseki-server`.
    4. You should see logs indicating the server has started on port 3030.
    5. Open your web browser and go to: [localhost:3030](localhost:3030).
3. Create dataset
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
2. run the initialisation script:

    ```bash
    python -m scripts.initData
    ```

Expected output:

```bash
Connecting to server to insert initialization data...
Initialization data inserted successfully.
```

*You only need to run this once. If you restart Fuseki (with persistent TDB2), the data remains. To reset the data, you can delete and recreate the dataset in Fuseki, then run this script again.*

## Running the Verification Tools

*Note: All commands must be executed from the root `perseusOntologyMSc/` directory using the `-m` flag to ensure modules import correctly.*

### 1. The Baseline Functional Simulation

Tests the semantic reasoning engine against all actors and states using static URIs.

```bash
python -m tests.functionalTest
```

Expected Output: You will see a console printout of the Access Matrix, showing GRANTED or DENIED for each actor in every state (ArrivalPortArea, PilotAtBoardingArea, etc.).

### 2. The Zero-Trust Gateway Test (mTLS)

Tests the end-to-end architecture by passing physical X.509 certificates through the Python gateway to extract the cryptographic identity before semantic evaluation.

```bash
python -m tests.zeroTrustTest
```

Expected Behaviour:
    - `GRANTED`: Actor has a valid certificate AND contextually relevant ODRL permissions for the current state.
    - `DENIED`: Actor has a valid certificate, but lacks operational relevance (e.g., wrong port call state or lateral movement attempt). Blocked at the application layer.
    - `403_REJECT`: Actor presents a forged or tampered certificate. Blocked immediately at the network edge (0.00 ms engine latency).

### 3. The Performance Benchmark

To prove the success of the architectural redesign (specifically the Singleton connection pooling), two benchmarks are provided.

```bash
python -m tests.benchmarkLegacyTest
```

Measures the raw execution speed of the unauthenticated SPARQL reasoning engine.

```bash
python -m tests.benchmarkPipelineTest
```

Measures the end-to-end latency, including disk I/O, X.509 parsing, string extraction, dictionary mapping, and SPARQL reasoning.

### 4. Manual Context Injection

Allows you to manually change the operational state of the port call in real-time.

```bash
python -m tests.changeState
```
