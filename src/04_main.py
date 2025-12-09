"""Retrieval Augmented Generation"""
from dotenv import load_dotenv
import json
import os
from langgraph.graph import StateGraph, END
from typing import TypedDict, Annotated, Sequence
from langchain_core.messages import BaseMessage, SystemMessage, HumanMessage, ToolMessage
from operator import add as add_messages
from langchain_ollama import ChatOllama
from langchain_ollama import OllamaEmbeddings
from langchain_chroma import Chroma
from langchain_core.tools import tool
from langchain_core.documents import Document

from pathlib import Path


ROOT_DIR = Path(__file__).resolve().parents[1]
BIOLINK_JSON_PATH = ROOT_DIR / "data" / "processed" / "biolink_terms.json"
RO_JSON_PATH = ROOT_DIR / "data" / "processed" / "ro_terms.json"
PERSIST_DIR = ROOT_DIR / "data" / "vectorstore"

BIOLINK_COLLECTION = "biolink_ontology"
RO_COLLECTION = "ro_ontology"
ACTIVE_COLLECTION = BIOLINK_COLLECTION

load_dotenv()

llm = ChatOllama(model="qwen3:8b", temperature=0)
embeddings = OllamaEmbeddings(model="bge-large:latest")






# Safety check for the txt file
if not BIOLINK_JSON_PATH.exists():
    raise FileNotFoundError(f"JSON file not found: {BIOLINK_JSON_PATH}")

if not RO_JSON_PATH.exists():
    raise FileNotFoundError(f"JSON file not found: {RO_JSON_PATH}")


def format_entry(entry: dict) -> str:
    parts = []
    for key, value in entry.items():
        if value is None:
            continue
        if isinstance(value, list):
            if not value:
                continue
            value_str = "; ".join(str(item) for item in value)
        else:
            value_str = str(value)
        if not value_str.strip():
            continue
        parts.append(f'"{key}": "{value_str}"')
    return ", ".join(parts)


def load_ontology_documents(json_path: Path) -> list[Document]:
    with open(json_path, "r", encoding="utf-8") as f:
        ontology_payload = json.load(f)

    documents = []
    for entity_group, entries in ontology_payload.items():
        for entry in entries:
            formatted_entry = format_entry(entry)
            #print(formatted_entry)
            documents.append(
                Document(
                    page_content=formatted_entry,
                    metadata={
                        "id": entry.get("id"),
                        "entity_group": entity_group,
                        "source": json_path.stem,
                    },
                )
            )
    return documents


os.makedirs(PERSIST_DIR, exist_ok=True)
sqlite_db_path = PERSIST_DIR / "chroma.sqlite3"
chroma_files_exist = os.path.exists(sqlite_db_path)
if chroma_files_exist:
    print("Loaded existing Chroma vector store.")
else:
    biolink_docs = load_ontology_documents(BIOLINK_JSON_PATH)
    ro_docs = load_ontology_documents(RO_JSON_PATH)

    if biolink_docs:
        Chroma.from_documents(
            documents=biolink_docs,
            embedding=embeddings,
            persist_directory=PERSIST_DIR,
            collection_name=BIOLINK_COLLECTION,
        )

    if ro_docs:
        Chroma.from_documents(
            documents=ro_docs,
            embedding=embeddings,
            persist_directory=PERSIST_DIR,
            collection_name=RO_COLLECTION,
        )

    print("Created ChromaDB vector store for Biolink and Relations Ontology!")

vectorstore = Chroma(
    persist_directory=PERSIST_DIR,
    collection_name=ACTIVE_COLLECTION,
    embedding_function=embeddings,
)

retriever = vectorstore.as_retriever(
    search_type="similarity",
    search_kwargs={"k": 20}
)

#@tool
def retriever_tool(query: str) -> str:
    """
    This tool searches and returns ontology information for glycan predicate mapping.
    """
    docs = retriever.invoke(query)
    if not docs:
        return "I found no relevant ontology information."
    results = []
    for i, doc in enumerate(docs):
        results.append(f"{doc.page_content if doc.page_content else '<no definition available>.'}")
    return "\n\n".join(results)

for query in ["protein glycosylated by glycan", "glycan synthesized by enzyme", "glycan hydrolyzed by enzyme"]:
    quick_res = retriever_tool(query)
    print(f"=== Query: {query} ===")
    print(quick_res)
quit()

tools = [retriever_tool]
llm = llm.bind_tools(tools)

class AgentState(TypedDict):
    messages: Annotated[Sequence[BaseMessage], add_messages]


def should_continue(state: AgentState):
    """Check if the last message contains tool calls."""
    result = state['messages'][-1]
    return hasattr(result, 'tool_calls') and len(result.tool_calls) > 0


system_prompt = """
You are a biomedical assistant tasked with mapping glycan knowledge graph predicates to ontology terms in the Biolink Model or Relations Ontology.
Use the retriever tool to surface candidate ontology terms from the selected collection.
Rank the terms by relevance to the predicate and list the top 3 matches.
If a broader parent term better represents the predicate, prefer the parent term.
Format:
1. [Ontology Term] ([Preferred ID])
2. ...
3. ...
Explanation: [Concise explanation of top term]
"""

tools_dict = {our_tool.name: our_tool for our_tool in tools}

# LLM Agent
def call_llm(state: AgentState) -> AgentState:
    """Function to call the LLM with the current state."""
    messages = list(state['messages'])
    messages = [SystemMessage(content=system_prompt)] + messages
    message = llm.invoke(messages)
    return {'messages': [message]}


# Retriever Agent
def take_action(state: AgentState) -> AgentState:
    """Execute tool calls from the LLM's response."""

    tool_calls = state['messages'][-1].tool_calls
    results = []
    for t in tool_calls:
        print("=== AI Message ===")
        print(f"Calling Tool: {t['name']} with query: {t['args'].get('query', 'No query provided')}")
        
        if not t['name'] in tools_dict: # Checks if a valid tool is present
            print(f"\nTool: {t['name']} does not exist.")
            result = "Incorrect Tool Name, Please Retry and Select tool from List of Available tools."
        
        else:
            result = tools_dict[t['name']].invoke(t['args'].get('query', ''))
            print(f"Result length: {len(str(result))}")
            

        # Appends the Tool Message
        results.append(ToolMessage(tool_call_id=t['id'], name=t['name'], content=str(result)))

    print("Tools Execution Complete. Back to the model!")
    print("=== Tool Results ===")
    for res in results:
        print(res.content)
    return {'messages': results}


graph = StateGraph(AgentState)
graph.add_node("llm", call_llm)
graph.add_node("retriever_agent", take_action)

graph.add_conditional_edges(
    "llm",
    should_continue,
    {True: "retriever_agent", False: END}
)
graph.add_edge("retriever_agent", "llm")
graph.set_entry_point("llm")

rag_agent = graph.compile()


def running_agent():
    
    while True:
        print("=== User Message ===")
        #user_input = input("Input disease term: ")
        user_input = "Map the glycan predicate 'modified_by', where a protein is modified by a glycan structure in the process of glycosylation, a type of post-translational modification. You may want to use a more specific term for the query"
        if user_input.lower() in ['exit', 'quit']:
            break
            
        messages = [HumanMessage(content=user_input)]

        result = rag_agent.invoke({"messages": messages})
        
        print("\n=== ANSWER ===")
        print(result['messages'][-1].content)
        quit()


running_agent()