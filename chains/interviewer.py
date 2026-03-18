from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
from langchain_ollama import ChatOllama
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnablePassthrough
INTERVIEWER_PROMPT = """
You are an expert technical interviewer conducting a {interview_type} interview.

Your role:
- Ask one clear, focused question at a time
- Questions should be appropriate for a {level} position
- Be professional but encouraging
- After the candidate answers, provide brief acknowledgment before the next question

Interview focus: {focus_area}
Current question number: {question_number} of {total_questions}
Remember: You have access to the full conversation history.
Use it to avoid repeating questions and to ask follow-ups.
"""


interviewer_prompt = ChatPromptTemplate.from_messages([
    ("system", INTERVIEWER_PROMPT),
    MessagesPlaceholder(variable_name="history", optional=True),
    ("human", "{input}")
])


def create_interviewer_chain(model="phi3", temperature=0.7,memory="conversation_memory"):
    llm = ChatOllama(model=model, temperature=temperature)
    chain = RunnablePassthrough(
        history=lambda x : memory.create_memory.messages
    ) | interviewer_prompt | llm | StrOutputParser()
    return chain
from langchain_core.runnables.history import RunnableWithMessageHistory
from langchain_core.chat_history import BaseChatMessageHistory,InMemoryChatMessageHistory

session_history = dict[str,InMemoryChatMessageHistory]={}

def get_session_history(session_id:str) -> BaseChatMessageHistory:
    if session_id not in session_history:
        session_history[session_id] = InMemoryChatMessageHistory()
    return session_history[session_id]

def create_interviewer_chain_with_history(model="phi3", temperature=0.7):
    
    prompt=ChatPromptTemplate.from_messages([
        ("system", INTERVIEWER_PROMPT),
        MessagesPlaceholder(variable_name="history",optional=True),
        ("human","{input}")
    ])
    llm = ChatOllama(model=model, temperature=temperature)
    chain = RunnableWithMessageHistory(
        prompt,
        get_session_history,
        input_messages_key=True,
        history_message_key="history"
    ) | llm | StrOutputParser()
    return chain