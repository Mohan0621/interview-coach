from langchain_ollama import ChatOllama
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.runnables import RunnablePassthrough
from langchain_core.output_parsers import StrOutputParser

def format_docs(docs):
    return "\n\n".join(doc.page_content for doc in docs)

def create_question_generator(retriever):
    prompt=ChatPromptTemplate.from_messages([(
        "system", """You are an expert technical interviewer.

Generate a relevant interview question based on the job requirements below.
The question should:
- Test specific skills mentioned in the job description
- Be appropriate for the candidate's level
- Be clear and focused on one topic

Job Requirements Context:
{context}
"""),
        ("human", """Generate a {difficulty} level question about {topic}.

Previous questions asked: {previous_questions}

Ensure this question is different from previous ones.""")
   
    ])
    llm=ChatOllama(model="phi3", temperature=0.7)
    chain =( {
            "context": lambda x: format_docs(retriever.invoke(x["topic"])),
            "difficulty": lambda x: x["difficulty"],
            "topic": lambda x: x["topic"],
            "previous_questions": lambda x: x.get("previous_questions", "None")
        }| prompt | StrOutputParser() | RunnablePassthrough())
    return chain