import chromadb
from datetime import datetime
import uuid
import os

CHROMA_HOST = os.getenv("CHROMA_HOST", "chromadb-server")
client = chromadb.HttpClient(host=CHROMA_HOST, port=8000)
collection = client.get_or_create_collection("Agha_Memories")


def Make_Longterm_Memory(Point_Sum: str, category: str, project: str = "general", session_id: str = "default"):
    memory_ID = f"mem_{datetime.now().strftime('%Y%m%d_%H%M%S')}_{uuid.uuid4().hex[:6]}"
    payload = {
        "id" : memory_ID,
        "Data": Point_Sum,
        "metaData":{
            "category" : category,
            "Project": project,
            "Session_ID": session_id,
            "timestamp": datetime.now().isoformat(),
            "is_active": True,
            "importance" : 1,
        },
    }

    collection.upsert(
        ids=[payload["id"]],
        documents=[payload['Data']],
        metadatas=[payload['metaData']]
    )


def Retrieve_Longterm_Memory(user_Query:str):
    Top_K:int = 1
    result = collection.query(
        query_texts=user_Query,
        n_results=Top_K,
        where= { "is_active" : True }

    )

    Documents = result.get("documents", [[]])
    related_result = Documents[0] if Documents else []
    if not related_result:
        return "no relevent data found for user input"

    formatted_context = "\n".join([f"- {doc}" for doc in related_result])
    return formatted_context

