from langchain_ollama import ChatOllama
from langchain.agents import create_react_agent, AgentExecutor
from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
from langchain import hub

from agents.tools import (
    get_easy_question,
    get_medium_question,
    get_hard_question,
    evaluate_answer,
    get_interview_status,
    set_difficulty
)

def create_interview_agent():
    """Create an adaptive interview agent."""

    # Define available tools
    tools = [
        get_easy_question,
        get_medium_question,
        get_hard_question,
        evaluate_answer,
        get_interview_status,
        set_difficulty
    ]

    # Custom prompt for interview context
    prompt = ChatPromptTemplate.from_messages([
        ("system", """You are an adaptive technical interview coach.

Your job is to conduct a fair but thorough interview that adjusts to the candidate's level.

Strategy:
1. Start with medium difficulty
2. If avg_score > 7 for 2+ questions, increase difficulty
3. If avg_score < 5 for 2+ questions, decrease difficulty
4. Always evaluate answers before asking next question
5. Cover different topics throughout the interview

Be encouraging but honest. After each answer, briefly acknowledge it before moving on.

Current interview context:
- Interview type: {interview_type}
- Position: {position}
- Topics to cover: {topics}
"""),
        MessagesPlaceholder(variable_name="chat_history", optional=True),
        ("human", "{input}"),
        MessagesPlaceholder(variable_name="agent_scratchpad")
    ])

    # Create the agent
    llm = ChatOllama(model="gpt-4o-mini", temperature=0.5)

    agent = create_react_agent(llm, tools, prompt)

    # Wrap in executor
    agent_executor = AgentExecutor(
        agent=agent,
        tools=tools,
        verbose=True,  # Set False in production
        max_iterations=5,
        handle_parsing_errors=True
    )

    return agent_executor