# Summary
This mini-project provides a quick embeddings search of query predicate key terms against the Biolink and Relations Ontology terms (including classes, object properties, and datatype properties).

**Embeddings search** (or semantic search), is a method of retrieving information based on meaning and concepts rather than exact keywords. The system first converts text (**our query, e.g. glycosylated_by**) into numerical vectors called embeddings, which are then stored in a vector database (ChromaDB, in our case). The system then finds the most similar vectors (top k) in the database to return the most conceptually relevant results.

This tool covers the pipeline for the downloading and processing of the ontology files (you need not rerun Python scripts 01 - 03). Main execution is in `src/04_main.py`, where the vector database is being initialized (on first time running, using the `bge-large` embeddings model) and the embeddings search is being done.
> [!NOTE]
> LLM synthesis of answers are supported in this script, but such feature is temporarily disabled in our given use case.
> To re-enable this feature, uncomment line 122 `@tool` and delete line 135-139 (the `for` loop ... `quit()`)

# Usage
> [!NOTE]
> This section is tailored to HPC environments running on a slurm system. Make sure Ollama has been pre-installed.

## 1. Installing Ollama models

```bash
# On terminal window A
module load ollama && ollama serve
```

Now, open another terminal window
```bash
# On terminal window B
module load ollama
```
```bash
ollama pull deepseek-r1:latest && ollama pull bge-large:latest && ollama pull qwen3:8b
```
On completion, you should be able to see the downloaded models:
```bash
ollama list
```
```
> NAME                  ID              SIZE      MODIFIED    
> bge-large:latest      b3d71c928059    670 MB    7 days ago     
> qwen3:8b              500a1f067a9f    5.2 GB    2 weeks ago        
> deepseek-r1:latest    6995872bfe4c    5.2 GB    3 weeks ago   
```
After confirming the models are there, close both windows *A* and *B* and open a new one

## 2. Running the property mapper

```bash
git clone https://github.com/cyruschay/rdf_property_mapping.git && cd rdf_property_mapping
```

Install dependencies in `requirements.txt`
```bash
pip install -r requirements.txt
```
```bash
cd src/
```

```bash
sbatch template.sh
```

Run `squeue` to check progress
```bash
squeue
```

Check output in `slurm_logs/`. The output file should have the format `slurm-*_output.txt`.

To change the queries for the retriever, manually modify line 135 in `src/04_main.py` and rerun `sbatch emplate.sh`

---

## Results

### Relations Ontology ###
```
=== Query: protein glycosylated by glycan ===

"id": "http://purl.obolibrary.org/obo/RO_0002024", "type": "ObjectProperty", "label": "directly positively regulated by", "definition": "Process(P2) is directly postively regulated by process(P1) iff: P1 positively regulates P2 via direct physical interaction between an agent executing P1 (or some part of P1) and an agent executing P2 (or some part of P2).  For example, if protein A has protein binding activity(P1) that targets protein B and this binding positively regulates the kinase activity (P2) of protein B then P2 is directly postively regulated by P1."

"id": "http://purl.obolibrary.org/obo/RO_0002104", "type": "ObjectProperty", "label": "has plasma membrane part", "definition": "Holds between a cell c and a protein complex or protein p if and only if that cell has as part a plasma_membrane[GO:0005886], and that plasma membrane has p as part."

"id": "http://purl.obolibrary.org/obo/GO_0004842", "type": "Class", "label": "ubiquitin-protein transferase activity", "definition": "Catalysis of the transfer of ubiquitin from one protein to another via the reaction X-Ub + Y = Y-Ub + X, where both X-Ub and Y-Ub are covalent linkages."

"id": "http://purl.obolibrary.org/obo/RO_0002023", "type": "ObjectProperty", "label": "directly negatively regulated by", "definition": "Process(P2) is directly negatively regulated by process(P1) iff: P1 negatively regulates P2 via direct physical interaction between an agent executing P1 (or some part of P1) and an agent executing P2 (or some part of P2).  For example, if protein A has protein binding activity(P1) that targets protein B and this binding  negatively regulates the kinase activity (P2) of protein B then P2 directly negatively regulated by P1."

"id": "http://purl.obolibrary.org/obo/RO_0002432", "type": "ObjectProperty", "label": "is active in", "definition": "c executes activity in d if and only if c enables p and p occurs_in d.  Assuming no action at a distance by gene products, if a gene product enables (is capable of) a process that occurs in some structure, it must have at least some part in that structure.", "alt_labels": "executes activity in"

"id": "http://purl.obolibrary.org/obo/RO_0011008", "type": "ObjectProperty", "label": "increases by expression quantity of", "definition": "The entity A has an activity that up-regulates by expression the quantity of B. The up-regulation is due to A having an effect on an intermediate entity (typically a DNA or mRNA element) which can produce B.

For example, protein A (transcription factor) indirectly increases by expression the quantity of protein B (gene product) if and only if A positively regulates the process of transcription or translation of a nucleic acid element that produces B."

"id": "http://purl.obolibrary.org/obo/RO_0002205", "type": "ObjectProperty", "label": "has gene product", "definition": "x has gene product y if and only if x is a gene (SO:0000704) that participates in some gene expression process (GO:0010467) where the output of that process is either y or something that is ribosomally translated from y"

"id": "http://purl.obolibrary.org/obo/RO_0002445", "type": "ObjectProperty", "label": "parasitized by", "definition": "Inverse of parasite of", "alt_labels": "has parasite; parasitised by"

"id": "http://purl.obolibrary.org/obo/RO_0002564", "type": "ObjectProperty", "label": "molecular interaction relation helper property"

"id": "http://purl.obolibrary.org/obo/GO_0003674", "type": "Class", "label": "gene product or complex activitymolecular_function", "definition": "A molecular process that can be carried out by the action of a single macromolecular machine, usually via direct physical interactions with other molecular entities. Function in this sense denotes an action, or activity, that a gene product (or a complex) performs."

"id": "http://purl.obolibrary.org/obo/RO_0002204", "type": "ObjectProperty", "label": "gene product of", "definition": "definition "x has gene product of y if and only if y is a gene (SO:0000704) that participates in some gene expression process (GO:0010467) where the output of that process is either y or something that is ribosomally translated from x""

"id": "http://purl.obolibrary.org/obo/RO_0002447", "type": "ObjectProperty", "label": "phosphorylates", "alt_labels": "An interaction relation between x and y in which x catalyzes a reaction in which a phosphate group is added to y."

"id": "http://purl.obolibrary.org/obo/RO_0002481", "type": "ObjectProperty", "label": "is kinase activity"

"id": "http://purl.obolibrary.org/obo/RO_0020336", "type": "ObjectProperty", "label": "monitors exposure to", "definition": "A relationship between a serially-measured biomarker 'b' and an exposure agent 'e', where 'b' is used to provide evidence of exposure to 'e'."

"id": "http://purl.obolibrary.org/obo/GO_0019107", "type": "Class", "label": "myristoyltransferase activity", "definition": "Catalysis of the transfer of a myristoyl (CH3-[CH2]12-CO-) group to an acceptor molecule."

"id": "http://purl.obolibrary.org/obo/RO_0010002", "type": "ObjectProperty", "label": "is carrier of", "definition": "*b* is carrier of *c* at time *t* if and only if *c* *g-depends on* *b* at *t*"

"id": "http://purl.obolibrary.org/obo/RO_0018002", "type": "ObjectProperty", "label": "myristoylates", "definition": "A molecularly-interacts-with relationship between two entities, where the subject catalyzes a myristoylation activity that takes the object as input"

"id": "http://purl.obolibrary.org/obo/RO_0002256", "type": "ObjectProperty", "label": "developmentally induced by", "definition": "t1 induced_by t2 if there is a process of developmental induction (GO:0031128) with t1 and t2 as interacting participants. t2 causes t1 to change its fate from a precursor material anatomical entity type T to T', where T' develops_from T", "alt_labels": "induced by"

"id": "http://purl.obolibrary.org/obo/RO_0002450", "type": "ObjectProperty", "label": "directly positively regulates activity of", "definition": "The entity A, immediately upstream of the entity B, has an activity that positively regulates an activity performed by B. 
For example, A and B may be gene products and binding of B by A positively regulates the kinase activity of B.", "alt_labels": "directly activates"

"id": "http://purl.obolibrary.org/obo/RO_0002471", "type": "ObjectProperty", "label": "is eaten by", "definition": "Inverse of eats", "alt_labels": "eaten by; is target of eating interaction with"


=== Query: glycan synthesized by enzyme ===

"id": "http://purl.obolibrary.org/obo/GO_0019107", "type": "Class", "label": "myristoyltransferase activity", "definition": "Catalysis of the transfer of a myristoyl (CH3-[CH2]12-CO-) group to an acceptor molecule."

"id": "http://purl.obolibrary.org/obo/RO_0002432", "type": "ObjectProperty", "label": "is active in", "definition": "c executes activity in d if and only if c enables p and p occurs_in d.  Assuming no action at a distance by gene products, if a gene product enables (is capable of) a process that occurs in some structure, it must have at least some part in that structure.", "alt_labels": "executes activity in"

"id": "http://purl.obolibrary.org/obo/RO_0002204", "type": "ObjectProperty", "label": "gene product of", "definition": "definition "x has gene product of y if and only if y is a gene (SO:0000704) that participates in some gene expression process (GO:0010467) where the output of that process is either y or something that is ribosomally translated from x""

"id": "http://purl.obolibrary.org/obo/GO_0016301", "type": "Class", "label": "kinase activity", "definition": "Catalysis of the transfer of a phosphate group, usually from ATP, to a substrate molecule."

"id": "http://purl.obolibrary.org/obo/RO_0002205", "type": "ObjectProperty", "label": "has gene product", "definition": "x has gene product y if and only if x is a gene (SO:0000704) that participates in some gene expression process (GO:0010467) where the output of that process is either y or something that is ribosomally translated from y"

"id": "http://purl.obolibrary.org/obo/RO_0002512", "type": "ObjectProperty", "label": "ribosomal translation of", "definition": "x is the ribosomal translation of y if and only if a ribosome reads x through a series of triplet codon-amino acid adaptor activities (GO:0030533) and produces y"

"id": "http://purl.obolibrary.org/obo/GO_0003674", "type": "Class", "label": "gene product or complex activitymolecular_function", "definition": "A molecular process that can be carried out by the action of a single macromolecular machine, usually via direct physical interactions with other molecular entities. Function in this sense denotes an action, or activity, that a gene product (or a complex) performs."

"id": "http://purl.obolibrary.org/obo/GO_0004842", "type": "Class", "label": "ubiquitin-protein transferase activity", "definition": "Catalysis of the transfer of ubiquitin from one protein to another via the reaction X-Ub + Y = Y-Ub + X, where both X-Ub and Y-Ub are covalent linkages."

"id": "http://purl.obolibrary.org/obo/RO_0003000", "type": "ObjectProperty", "label": "produces", "definition": "a produces b if some process that occurs_in a has_output b, where a and b are material entities. Examples: hybridoma cell line produces monoclonal antibody reagent; chondroblast produces avascular GAG-rich matrix."

"id": "http://purl.obolibrary.org/obo/RO_0018002", "type": "ObjectProperty", "label": "myristoylates", "definition": "A molecularly-interacts-with relationship between two entities, where the subject catalyzes a myristoylation activity that takes the object as input"

"id": "http://purl.obolibrary.org/obo/RO_0002447", "type": "ObjectProperty", "label": "phosphorylates", "alt_labels": "An interaction relation between x and y in which x catalyzes a reaction in which a phosphate group is added to y."

"id": "http://purl.obolibrary.org/obo/GO_0008150", "type": "Class", "label": "biological processbiological_process", "definition": "A biological process is the execution of a genetically-encoded biological module or program. It consists of all the steps required to achieve the specific biological objective of the module. A biological process is accomplished by a particular set of molecular functions carried out by specific gene products (or macromolecular complexes), often in a highly regulated manner and in a particular temporal sequence."

"id": "http://purl.obolibrary.org/obo/RO_0011008", "type": "ObjectProperty", "label": "increases by expression quantity of", "definition": "The entity A has an activity that up-regulates by expression the quantity of B. The up-regulation is due to A having an effect on an intermediate entity (typically a DNA or mRNA element) which can produce B.

For example, protein A (transcription factor) indirectly increases by expression the quantity of protein B (gene product) if and only if A positively regulates the process of transcription or translation of a nucleic acid element that produces B."

"id": "http://purl.obolibrary.org/obo/RO_0002292", "type": "ObjectProperty", "label": "expresses", "definition": "y expresses x if and only if there is a gene expression process (GO:0010467) that occurs in y, and one of the following holds: (i) x is a gene, and x is transcribed into a transcript as part of the gene expression process (ii) x is a transcript, and x was transcribed from a gene as part of the gene expression process (iii) x is a mature gene product (protein or RNA), and x was translated or otherwise processed from a transcript that was transcribed as part of the gene expression process."

"id": "http://purl.obolibrary.org/obo/RO_0002589", "type": "ObjectProperty", "label": "results in catabolism of", "definition": "p results in catabolism of c if and only if p is a catabolic process, and the execution of p results in c being broken into smaller parts with energy being released."

"id": "http://purl.obolibrary.org/obo/RO_0002481", "type": "ObjectProperty", "label": "is kinase activity"

"id": "http://purl.obolibrary.org/obo/RO_0002104", "type": "ObjectProperty", "label": "has plasma membrane part", "definition": "Holds between a cell c and a protein complex or protein p if and only if that cell has as part a plasma_membrane[GO:0005886], and that plasma membrane has p as part."

"id": "http://purl.obolibrary.org/obo/RO_0012001", "type": "ObjectProperty", "label": "has small molecule activator", "definition": "a relation between a process and a continuant, in which the process is activated by the small molecule continuant"

"id": "http://purl.obolibrary.org/obo/RO_0002024", "type": "ObjectProperty", "label": "directly positively regulated by", "definition": "Process(P2) is directly postively regulated by process(P1) iff: P1 positively regulates P2 via direct physical interaction between an agent executing P1 (or some part of P1) and an agent executing P2 (or some part of P2).  For example, if protein A has protein binding activity(P1) that targets protein B and this binding positively regulates the kinase activity (P2) of protein B then P2 is directly postively regulated by P1."

"id": "http://purl.obolibrary.org/obo/RO_0012005", "type": "ObjectProperty", "label": "is small molecule activator of", "definition": "a relation between a continuant and a process, in which the continuant is a small molecule that activates the process"


=== Query: glycan hydrolyzed by enzyme ===

"id": "http://purl.obolibrary.org/obo/RO_0002432", "type": "ObjectProperty", "label": "is active in", "definition": "c executes activity in d if and only if c enables p and p occurs_in d.  Assuming no action at a distance by gene products, if a gene product enables (is capable of) a process that occurs in some structure, it must have at least some part in that structure.", "alt_labels": "executes activity in"

"id": "http://purl.obolibrary.org/obo/GO_0019107", "type": "Class", "label": "myristoyltransferase activity", "definition": "Catalysis of the transfer of a myristoyl (CH3-[CH2]12-CO-) group to an acceptor molecule."

"id": "http://purl.obolibrary.org/obo/RO_0002589", "type": "ObjectProperty", "label": "results in catabolism of", "definition": "p results in catabolism of c if and only if p is a catabolic process, and the execution of p results in c being broken into smaller parts with energy being released."

"id": "http://purl.obolibrary.org/obo/GO_0016301", "type": "Class", "label": "kinase activity", "definition": "Catalysis of the transfer of a phosphate group, usually from ATP, to a substrate molecule."

"id": "http://purl.obolibrary.org/obo/RO_0002024", "type": "ObjectProperty", "label": "directly positively regulated by", "definition": "Process(P2) is directly postively regulated by process(P1) iff: P1 positively regulates P2 via direct physical interaction between an agent executing P1 (or some part of P1) and an agent executing P2 (or some part of P2).  For example, if protein A has protein binding activity(P1) that targets protein B and this binding positively regulates the kinase activity (P2) of protein B then P2 is directly postively regulated by P1."

"id": "http://purl.obolibrary.org/obo/GO_0004842", "type": "Class", "label": "ubiquitin-protein transferase activity", "definition": "Catalysis of the transfer of ubiquitin from one protein to another via the reaction X-Ub + Y = Y-Ub + X, where both X-Ub and Y-Ub are covalent linkages."

"id": "http://purl.obolibrary.org/obo/RO_0002481", "type": "ObjectProperty", "label": "is kinase activity"

"id": "http://purl.obolibrary.org/obo/RO_0002111", "type": "ObjectProperty", "label": "releases neurotransmitter", "alt_labels": "has neurotransmitter"

"id": "http://purl.obolibrary.org/obo/RO_0002205", "type": "ObjectProperty", "label": "has gene product", "definition": "x has gene product y if and only if x is a gene (SO:0000704) that participates in some gene expression process (GO:0010467) where the output of that process is either y or something that is ribosomally translated from y"

"id": "http://purl.obolibrary.org/obo/RO_0002249", "type": "ObjectProperty", "label": "active ingredient in", "definition": "inverse of has active ingredient"

"id": "http://purl.obolibrary.org/obo/RO_0002023", "type": "ObjectProperty", "label": "directly negatively regulated by", "definition": "Process(P2) is directly negatively regulated by process(P1) iff: P1 negatively regulates P2 via direct physical interaction between an agent executing P1 (or some part of P1) and an agent executing P2 (or some part of P2).  For example, if protein A has protein binding activity(P1) that targets protein B and this binding  negatively regulates the kinase activity (P2) of protein B then P2 directly negatively regulated by P1."

"id": "http://purl.obolibrary.org/obo/RO_0018002", "type": "ObjectProperty", "label": "myristoylates", "definition": "A molecularly-interacts-with relationship between two entities, where the subject catalyzes a myristoylation activity that takes the object as input"

"id": "http://purl.obolibrary.org/obo/RO_0002457", "type": "ObjectProperty", "label": "acquires nutrients from", "definition": "Inverse of provides nutrients for"

"id": "http://purl.obolibrary.org/obo/RO_0002204", "type": "ObjectProperty", "label": "gene product of", "definition": "definition "x has gene product of y if and only if y is a gene (SO:0000704) that participates in some gene expression process (GO:0010467) where the output of that process is either y or something that is ribosomally translated from x""

"id": "http://purl.obolibrary.org/obo/RO_0002104", "type": "ObjectProperty", "label": "has plasma membrane part", "definition": "Holds between a cell c and a protein complex or protein p if and only if that cell has as part a plasma_membrane[GO:0005886], and that plasma membrane has p as part."

"id": "http://purl.obolibrary.org/obo/RO_0002435", "type": "ObjectProperty", "label": "genetically interacts with"

"id": "http://purl.obolibrary.org/obo/RO_0004006", "type": "ObjectProperty", "label": "has partial material basis in germline mutation in"

"id": "http://purl.obolibrary.org/obo/RO_0002600", "type": "ObjectProperty", "label": "capable of upregulating or causing pathological process", "definition": "Holds between a material entity c and a pathological process p if and only if c is capable of some activity a, where a negatively regulates p.", "alt_labels": "causes disease"

"id": "http://purl.obolibrary.org/obo/RO_0002641", "type": "ObjectProperty", "label": "has intracellular endoparasite", "definition": "inverse of intracellular endoparasite of"

"id": "http://purl.obolibrary.org/obo/RO_0002445", "type": "ObjectProperty", "label": "parasitized by", "definition": "Inverse of parasite of", "alt_labels": "has parasite; parasitised by"
============================================
```

### Biolink ###
```
=== Query: protein glycosylated by glycan ===

"id": "biolink:CausalMechanismQualifierEnum#glycosylation", "type": "Class", "label": "glycosylation"

"id": "biolink:GeneOrGeneProductOrChemicalEntityAspectEnum#glycosylation", "type": "Class", "label": "glycosylation"

"id": "biolink:GeneOrGeneProductOrChemicalEntityAspectEnum#o_linked_glycosylation", "type": "Class", "label": "o_linked_glycosylation"

"id": "biolink:GeneOrGeneProductOrChemicalEntityAspectEnum#n_linked_glycosylation", "type": "Class", "label": "n_linked_glycosylation"

"id": "biolink:CausalMechanismQualifierEnum#deglycosylation", "type": "Class", "label": "deglycosylation"

"id": "biolink:GeneOrGeneProductOrChemicalEntityAspectEnum#glycation", "type": "Class", "label": "glycation"

"id": "biolink:GeneOrGeneProductOrChemicalEntityAspectEnum#palmitoylation", "type": "Class", "label": "palmitoylation"

"id": "biolink:CausalMechanismQualifierEnum#palmitoylation", "type": "Class", "label": "palmitoylation"

"id": "biolink:GeneOrGeneProductOrChemicalEntityAspectEnum#glutathionylation", "type": "Class", "label": "glutathionylation"

"id": "biolink:GeneOrGeneProductOrChemicalEntityAspectEnum#glucuronidation", "type": "Class", "label": "glucuronidation"

"id": "biolink:GeneOrGeneProductOrChemicalEntityAspectEnum#ADP-ribosylation", "type": "Class", "label": "ADP-ribosylation"

"id": "biolink:GeneOrGeneProductOrChemicalEntityAspectEnum#acylation", "type": "Class", "label": "acylation"

"id": "biolink:GeneOrGeneProductOrChemicalEntityAspectEnum#ribosylation", "type": "Class", "label": "ribosylation"

"id": "biolink:GeneOrGeneProductOrChemicalEntityAspectEnum#acetylation", "type": "Class", "label": "acetylation"

"id": "biolink:CausalMechanismQualifierEnum#ADP-ribosylation", "type": "Class", "label": "ADP-ribosylation"

"id": "biolink:GeneOrGeneProductOrChemicalEntityAspectEnum#farnesylation", "type": "Class", "label": "farnesylation"

"id": "biolink:GeneOrGeneProductOrChemicalEntityAspectEnum#sumoylation", "type": "Class", "label": "sumoylation"

"id": "biolink:CausalMechanismQualifierEnum#acetylation", "type": "Class", "label": "acetylation"

"id": "biolink:GeneOrGeneProductOrChemicalEntityAspectEnum#carbamoylation", "type": "Class", "label": "carbamoylation"

"id": "biolink:CausalMechanismQualifierEnum#sumoylation", "type": "Class", "label": "sumoylation"


=== Query: glycan synthesized by enzyme ===

"id": "biolink:GeneOrGeneProductOrChemicalEntityAspectEnum#glycosylation", "type": "Class", "label": "glycosylation"

"id": "biolink:CausalMechanismQualifierEnum#glycosylation", "type": "Class", "label": "glycosylation"

"id": "biolink:GeneOrGeneProductOrChemicalEntityAspectEnum#o_linked_glycosylation", "type": "Class", "label": "o_linked_glycosylation"

"id": "biolink:GeneOrGeneProductOrChemicalEntityAspectEnum#n_linked_glycosylation", "type": "Class", "label": "n_linked_glycosylation"

"id": "biolink:GeneOrGeneProductOrChemicalEntityAspectEnum#glycation", "type": "Class", "label": "glycation"

"id": "biolink:CausalMechanismQualifierEnum#deglycosylation", "type": "Class", "label": "deglycosylation"

"id": "biolink:GeneOrGeneProductOrChemicalEntityAspectEnum#glucuronidation", "type": "Class", "label": "glucuronidation"

"id": "biolink:GeneOrGeneProductOrChemicalEntityAspectEnum#ADP-ribosylation", "type": "Class", "label": "ADP-ribosylation"

"id": "biolink:GeneOrGeneProductOrChemicalEntityAspectEnum#synthesis", "type": "Class", "label": "synthesis"

"id": "biolink:GeneOrGeneProductOrChemicalEntityAspectEnum#ribosylation", "type": "Class", "label": "ribosylation"

"id": "biolink:GeneOrGeneProductOrChemicalEntityAspectEnum#glutathionylation", "type": "Class", "label": "glutathionylation"

"id": "biolink:GeneOrGeneProductOrChemicalEntityAspectEnum#myristoylation", "type": "Class", "label": "myristoylation"

"id": "biolink:GeneOrGeneProductOrChemicalEntityAspectEnum#farnesylation", "type": "Class", "label": "farnesylation"

"id": "biolink:GeneOrGeneProductOrChemicalEntityAspectEnum#palmitoylation", "type": "Class", "label": "palmitoylation"

"id": "biolink:CausalMechanismQualifierEnum#ADP-ribosylation", "type": "Class", "label": "ADP-ribosylation"

"id": "biolink:GeneOrGeneProductOrChemicalEntityAspectEnum#carbamoylation", "type": "Class", "label": "carbamoylation"

"id": "biolink:GeneOrGeneProductOrChemicalEntityAspectEnum#acylation", "type": "Class", "label": "acylation"

"id": "biolink:GeneOrGeneProductOrChemicalEntityAspectEnum#lipidation", "type": "Class", "label": "lipidation"

"id": "biolink:GeneOrGeneProductOrChemicalEntityAspectEnum#acetylation", "type": "Class", "label": "acetylation"

"id": "biolink:GeneOrGeneProductOrChemicalEntityAspectEnum#sulfation", "type": "Class", "label": "sulfation"


=== Query: glycan hydrolyzed by enzyme ===

"id": "biolink:CausalMechanismQualifierEnum#glycosylation", "type": "Class", "label": "glycosylation"

"id": "biolink:GeneOrGeneProductOrChemicalEntityAspectEnum#glycosylation", "type": "Class", "label": "glycosylation"

"id": "biolink:CausalMechanismQualifierEnum#deglycosylation", "type": "Class", "label": "deglycosylation"

"id": "biolink:GeneOrGeneProductOrChemicalEntityAspectEnum#n_linked_glycosylation", "type": "Class", "label": "n_linked_glycosylation"

"id": "biolink:GeneOrGeneProductOrChemicalEntityAspectEnum#o_linked_glycosylation", "type": "Class", "label": "o_linked_glycosylation"

"id": "biolink:GeneOrGeneProductOrChemicalEntityAspectEnum#glycation", "type": "Class", "label": "glycation"

"id": "biolink:GeneOrGeneProductOrChemicalEntityAspectEnum#hydrolysis", "type": "Class", "label": "hydrolysis"

"id": "biolink:CausalMechanismQualifierEnum#hydrolysis", "type": "Class", "label": "hydrolysis"

"id": "biolink:GeneOrGeneProductOrChemicalEntityAspectEnum#glucuronidation", "type": "Class", "label": "glucuronidation"

"id": "biolink:CausalMechanismQualifierEnum#de-ADP-ribosylation", "type": "Class", "label": "de-ADP-ribosylation"

"id": "biolink:GeneOrGeneProductOrChemicalEntityAspectEnum#ADP-ribosylation", "type": "Class", "label": "ADP-ribosylation"

"id": "biolink:CausalMechanismQualifierEnum#ADP-ribosylation", "type": "Class", "label": "ADP-ribosylation"

"id": "biolink:GeneOrGeneProductOrChemicalEntityAspectEnum#ribosylation", "type": "Class", "label": "ribosylation"

"id": "biolink:GeneOrGeneProductOrChemicalEntityAspectEnum#glutathionylation", "type": "Class", "label": "glutathionylation"

"id": "biolink:GeneOrGeneProductOrChemicalEntityAspectEnum#metabolic_processing", "type": "Class", "label": "metabolic_processing"

"id": "biolink:CausalMechanismQualifierEnum#acetylation", "type": "Class", "label": "acetylation"

"id": "biolink:CausalMechanismQualifierEnum#gtpase_activation", "type": "Class", "label": "gtpase_activation"

"id": "biolink:CausalMechanismQualifierEnum#palmitoylation", "type": "Class", "label": "palmitoylation"

"id": "biolink:GeneOrGeneProductOrChemicalEntityAspectEnum#palmitoylation", "type": "Class", "label": "palmitoylation"

"id": "biolink:CausalMechanismQualifierEnum#desumoylation", "type": "Class", "label": "desumoylation"
============================================
```
