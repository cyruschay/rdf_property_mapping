import json
from pathlib import Path
from rdflib import Graph, Namespace
from rdflib.namespace import RDF, RDFS, OWL, SKOS

RAW_DATA_DIR = Path(__file__).parents[1] / "data" / "raw"
BIOLINK_FILE = RAW_DATA_DIR / "biolink_model.owl.ttl"

BIOLINK_OUT_PATH = Path(__file__).parents[1] / "data" / "processed" / "biolink_terms.json"
BIOLINK_OUT_PATH.parent.mkdir(parents=True, exist_ok=True)

g = Graph()
g.parse(BIOLINK_FILE, format='ttl')

NAMESPACE = "https://w3id.org/biolink/vocab/"


def build_terms(g, rdf_type, kind_lbl):
    terms = []
    for s in g.subjects(RDF.type, rdf_type):
        # Filter subj starting with biolink namespace
        if not str(s).startswith(NAMESPACE):
            continue
        
        # subj (biolink:id)
        s_out = str(s).replace(NAMESPACE, "biolink:")
        """### Uncomment the following line if you want to use full IRI ("https://w3id.org/biolink/vocab/...") ###"""
        #s_out = str(s)
        
        # rdfs:label  and  skos:definition
        lbl_out, skos_def_out = "", ""
        for obj in g.objects(s, RDFS.label):
            lbl_out += str(obj)
        for obj in g.objects(s, SKOS.definition):
            skos_def_out += str(obj)
        skos_def_out = None if skos_def_out == "" else skos_def_out
        
        terms.append(
            {
                "id": s_out,
                "type": kind_lbl,
                "label": lbl_out,
                "definition": skos_def_out
            }
        )
    return terms

# Extract owl:Class, rdf:Property       
classes = build_terms(g, OWL.Class, "Class")
obj_props = build_terms(g, OWL.ObjectProperty, "ObjectProperty")
data_props = build_terms(g, OWL.DatatypeProperty, "DatatypeProperty") # Anything else?

json_out = {
    "classes": classes,
    "object_properties": obj_props,
    "data_properties": data_props
}

BIOLINK_OUT_PATH.write_text(json.dumps(json_out, indent=2, ensure_ascii=False))