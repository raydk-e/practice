import json
from typing import Dict,Any,List
from pydantic import BaseModel, Field, ValidationError
from langchain_ollama import ChatOllama
from langgraph.graph import StateGraph, END
import duckdb

db = duckdb.connect("local_warehouse.db")
db.execute("CREATE OR REPLACE TABLE users (id INTEGER, name VARCHAR, joined_date VARCHAR)")

class UserSchema(BaseModel):
    id : int
    name : str
    joined_date : str

class PipelineState(BaseModel):
    raw_payload: str
    parsed_records : List[Dict[str, Any]] = []
    error_message : str = ""
    retry_count: int

llm = ChatOllama(model="llama3.1", temperature=0)

def validate_and_parse(state: PipelineState):
    print(f"\n--- [Node] Attempting Ingestion (Attempt{state.retry_count + 1})---")
    try:
        data = json.loads(state.raw_payload)
        validated_date = [UserSchema(**item).model_dump() for item in data]
        return {"parsed_records" : validated_date, "error_message": ""}
    except Exception as e:
        return {"error_message": str(e)}

def ai_repair_data(state: PipelineState):
    print("--- [Node] Validation Failed. Routing to AI Repair Agent ... ---")

    prompt = f"""
    You are an Expert Data Engineer Agent. A raw API payload failed our Pydantic validation contract.

    Error Message: {state.error_message}
    Raw Corrupted Payload: {state.raw_payload}

    Fix the raw payload so it strictly fits this valid JSON list schema:
    [{{"id": int, "name": "string", "joined_date": "YYYY-MM-DD"}}]

    Return ONLY valid, raw JSON array. Do not include markdown codeblock or Explanation
    """
    response = llm.invoke(prompt)







