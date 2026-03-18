from pydantic import BaseModel, Field
from typing import List, Optional

class AnswerfeedBack(BaseModel):

    score: int = Field(
        description="A score from 1 to 10 indicating the quality of the answer.",
        ge=1,
        le=10
    )
    understanding: str = Field(
        description="Assessment of conceptual understanding"
    )
    communication: str = Field(
        description="How well they explained their answer"
    )
    strengths: List[str] = Field(
        description="Specific things the candidate did well"
    )
    improvements: List[str] = Field(
        description="Specific areas to improve"
    )
    follow_up_question: Optional[str] = Field(
        description="A follow-up question to probe deeper",
        default=None
    )


class InterviewReport(BaseModel):
    """Final interview evaluation report."""

    overall_score: int = Field(ge=1, le=10)
    recommendation: str = Field(
        description="hire / maybe / no_hire"
    )
    summary: str = Field(
        description="2-3 sentence overall assessment"
    )
    technical_skills: int = Field(ge=1, le=10)
    communication_skills: int = Field(ge=1, le=10)
    problem_solving: int = Field(ge=1, le=10)
    strengths: List[str]
    areas_to_improve: List[str]
    suggested_topics_to_study: List[str]


from langchain_ollama import ChatOllama
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import PydanticOutputParser


def create_evaluation_report_chain():
    llm = ChatOllama(model="phi3", temperature=0.4)

    parser = PydanticOutputParser(pydantic_object=InterviewReport)

    prompt = ChatPromptTemplate.from_messages([
        ("system", """You are generating a final interview evaluation report.

IMPORTANT RULES:

- All scores MUST be integers between 1 and 10
- overall_score MUST be between 1 and 10
- technical_skills MUST be integer 1–10 (NOT object)
- communication_skills MUST be integer 1–10
- problem_solving MUST be integer 1–10
- Do NOT return nested objects for scores
- Follow the JSON schema EXACTLY

Position: {position}
Level: {level}
Interview type: {interview_type}

{format_instructions}
"""),
        ("human", """Interview transcript:
{transcript}

Individual question scores: {scores}

Generate the final report.""")
    ])

    return prompt | llm | parser, parser
report_generator, parser = create_evaluation_report_chain()

report = report_generator.invoke({
    "position": "Senior Python Developer",
    "level": "senior",
    "interview_type": "technical",
    "transcript": "...",
    "scores": [7,8,6,7],
    "format_instructions": parser.get_format_instructions()
})
print(f"Overall: {report.overall_score}/10")
print(f"Recommendation: {report.recommendation}")
print(f"Summary: {report.summary}")