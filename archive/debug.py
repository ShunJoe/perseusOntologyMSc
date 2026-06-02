from SPARQLWrapper import SPARQLWrapper, JSON
import perseusCore as core

sparql = SPARQLWrapper(core.FUSEKI_QUERY_URL)
sparql.setReturnFormat(JSON)

# 1. Check if the state actually changed
query1 = core.PREFIXES + "SELECT ?state WHERE { <http://example.org/data#Visit_123> perseus:hasState ?state . }"
sparql.setQuery(query1)
res1 = sparql.query().convert()
print("1. Visit_123 State:", [b['state']['value'] for b in res1['results']['bindings']])

# 2. Check if the policies exist in the database
query2 = core.PREFIXES + "SELECT ?perm WHERE { ?perm rdf:type ?permType . ?permType owl:intersectionOf ?list . }"
sparql.setQuery(query2)
res2 = sparql.query().convert()
print(f"2. Policies Found (T-Box Loaded?): {len(res2['results']['bindings'])}")