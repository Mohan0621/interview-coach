from langchain_ollama import ChatOllama
from pydantic import BaseModel,Field
from typing import List, Optional
from langchain_core.output_parsers import PydanticOutputParser
class InterviewTopics(BaseModel):
    """Topics to cover in the interview."""
    must_have: List[str] = Field(description="Required skills to assess")
    nice_to_have: List[str] = Field(description="Optional skills to assess")
    soft_skills: List[str] = Field(description="Soft skills to evaluate")

def create_topic_extractor():
    llm = ChatOllama(model="phi3", temperature=0)
    parser = PydanticOutputParser(pydantic_object=InterviewTopics)
    return llm | parser

# Usage
extractor = create_topic_extractor()
topics = extractor.invoke("""Extract interview topics from this JD:

Senior Python Developer - requires async programming, FastAPI,
message queues, PostgreSQL. Nice to have: distributed systems, GraphQL.
""")