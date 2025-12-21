# Perseue Ontology User Guide

This repository contains the implementation of a Context-Aware Data-Permission Ontology designed for the PERSEUS Maritime Connectivity Platform.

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
    3. Dataset Name: Enter `/perseus` (Note: If you change this name, you must update the URLs in the Python scripts).
    4. Dataset Type: Select *Persistent (TDB2)*.
    5. Click *create dataset*.
4. Load the Ontology (T-Box)
    1. Click on the *Existing Datasets* tab (or *Dataset* button) find `/perseus` and click the *add data* button.
    2. Select the ontology file (`perusOntology.rdf`).
    3. Click "Upload now".

## Setting up the Python Client

1. Ensure your directy looks like this:

```plaintext
/perseus-access-control
- perseusCore.py       # Central logic & SPARQL query generator
- initData.py          # Script to populate the A-Box (Test Data)
- functionalTest.py    # Full lifecycle simulation (The "Access Matrix")
- benchmarkTest.py     # Performance measurement tool
- README.md
```

2. Install dependencies
The prototype requires the `SPARQLWrapper` library to communicate with Fuseki.
    1. Open up your terminal in the project folder.
    2. Install the library via pip:
    `pip install SPARQLWrapper`.

## Initialise the Knowledge Graph

Before running any tests, you must populate the database with the A-Box (instances of Actors, Port Calls, and Resources).

1. Ensure Fuseki is running
2. run the initialisation script: `python initData.py`
3. Expected output:

```bash
Connecting to server to insert initialization data...
Initialization data inserted successfully.
```

*You only need to run this once. If you restart Fuseki (with persistent TDB2), the data remains. To reset the data, you can delete and recreate the dataset in Fuseki, then run this script again.*

## Run the verification tools

1. Run the Functional Simulation:
`python functionalTest.py`
2. Expected Output: You will see a console printout of the Access Matrix, showing GRANTED or DENIED for each actor in every state (ArrivalPortArea, PilotAtBoardingArea, etc.).
3. Run the Performance Benchmark:
`python benchmarkTest.py`
Expected Output: The script will perform a warm-up phase and then output the average, minimum, and maximum latency in milliseconds (e.g., Average Latency: 5.73 ms).
