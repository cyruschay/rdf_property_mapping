import json
from pathlib import Path
from rdflib import Graph, Namespace, Literal
from rdflib.namespace import RDF, RDFS, OWL

RAW_DATA_DIR = Path(__file__).parents[1] / "data" / "raw"
RO_FILE = RAW_DATA_DIR / "ro.owl"

RO_OUT_PATH = Path(__file__).parents[1] / "data" / "processed" / "ro_terms.json"
RO_OUT_PATH.parent.mkdir(parents=True, exist_ok=True)


# OBO namespace and IAO annotation properties of interest
OBO = Namespace("http://purl.obolibrary.org/obo/")
IAO_EDITOR_PREFERRED = OBO["IAO_0000111"] # editor preferred term
IAO_DEFINITION = OBO["IAO_0000115"] # definition
IAO_ALT_LABEL = OBO["IAO_0000118"] # alternative label

NAMESPACE_ALL = ['IAO', 'BFO', 'OGMS', 'CL', 'CHEBI', 'OBI', 'PATO', 'COB', 'GO', 'UBERON', 'UPHENO', 'http://xmlns.com/foaf/0.1/image', 'RO', 'ENVO'] # NOT USED, just for your reference
NAMESPACE_BLACKLIST = []

def collect_terms(g: Graph, rdf_type, kind_lbl):
    terms = []

    for s in g.subjects(RDF.type, rdf_type):

        iri = str(s)
        if not iri.startswith("http://"):
            continue
        ns = iri.split(str(OBO))[-1].split("_")[0]
        if ns in NAMESPACE_BLACKLIST:
            continue
        
        lbl, editor_pref, definition = "", "", ""
        for obj in g.objects(s, RDFS.label):
            lbl += str(obj)
        lbl = None if lbl == "" else lbl
        for obj in g.objects(s, IAO_EDITOR_PREFERRED):
            editor_pref += str(obj)
        editor_pref = None if editor_pref == "" else editor_pref
        for obj in g.objects(s, IAO_DEFINITION):
            definition += str(obj)
        definition = None if definition == "" else definition
        
        alt_labels = []
        for obj in g.objects(s, IAO_ALT_LABEL):
            alt_labels.append(str(obj))
        alt_labels = None if alt_labels == [] else alt_labels

        terms.append(
            {
                "id": iri,
                "type": kind_lbl,  # "Class", "ObjectProperty", or "DatatypeProperty"
                "label": lbl,
                "definition": definition,
                "alt_labels": alt_labels,
                "editor_preferred_term": editor_pref,
            }
        )

    return terms


g = Graph()
g.parse(RO_FILE, format="xml")

obj_props = collect_terms(g, OWL.ObjectProperty, "ObjectProperty")
data_props = collect_terms(g, OWL.DatatypeProperty, "DatatypeProperty")
classes = collect_terms(g, OWL.Class, "Class")

result = {
    "classes": classes,
    "object_properties": obj_props,
    "datatype_properties": data_props,
}

RO_OUT_PATH.write_text(json.dumps(result, indent=2, ensure_ascii=False))