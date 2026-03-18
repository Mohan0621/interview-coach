'''from chains.interviewer import create_interviewer_with_history
from chains.evaluator import create_evaluator_simple, create_report_generator

def run_interview_with_feedback():
    interviewer = create_interviewer_with_history()
    evaluator = create_evaluator_simple()

    session_id = "interview_001"
    config = {"configurable": {"session_id": session_id}}

    interview_config = {
        "interview_type": "technical Python",
        "level": "senior",
        "focus_area": "Python internals"
    }

    scores = []
    transcript = []

    # Start interview
    question = interviewer.invoke(
        {**interview_config, "input": "Start the interview"},
        config=config
    )
    print(f"\nInterviewer: {question}\n")
    current_question = question

    for i in range(5):  # 5 questions
        answer = input("You: ")
        if answer.lower() == 'quit':
            break

        # Evaluate the answer
        feedback = evaluator.invoke({
            "question": current_question,
            "level": "senior",
            "answer": answer
        })

        scores.append(feedback.score)
        transcript.append(f"Q: {current_question}\nA: {answer}")

        # Show score
        print(f"\n[Score: {feedback.score}/10 - {feedback.understanding}]")
        if feedback.improvements:
            print(f"[Tip: {feedback.improvements[0]}]")

        # Get next question
        next_input = f"The candidate answered: {answer}"
        if feedback.follow_up_question:
            next_input += f"\n\nConsider asking this follow-up: {feedback.follow_up_question}"

        question = interviewer.invoke(
            {**interview_config, "input": next_input},
            config=config
        )
        print(f"\nInterviewer: {question}\n")
        current_question = question

    # Generate final report
    print("\n" + "=" * 50)
    print("INTERVIEW REPORT")
    print("=" * 50)

    report_gen = create_report_generator()
    report = report_gen.invoke({
        "position": "Senior Python Developer",
        "level": "senior",
        "interview_type": "technical",
        "transcript": "\n\n".join(transcript),
        "scores": scores
    })

    print(f"\nOverall Score: {report.overall_score}/10")
    print(f"Recommendation: {report.recommendation.upper()}")
    print(f"\nSummary: {report.summary}")
    print(f"\nStrengths:")
    for s in report.strengths:
        print(f"  ✓ {s}")
    print(f"\nAreas to Improve:")
    for a in report.areas_to_improve:
        print(f"  • {a}")

from rag.setup import setup_interview_rag

def run_rag_interview():
    # Setup RAG
    rag_components = setup_interview_rag("data/job_descriptions/senior_python.txt")
    question_gen = rag_components["question_generator"]

    # Topics to cover (could also be extracted from JD)
    topics = [
        "async programming",
        "FastAPI",
        "message queues",
        "database design",
        "containerization"
    ]

    previous_questions = []

    print("=" * 50)
    print("RAG-Powered Interview Questions")
    print("=" * 50)

    for i, topic in enumerate(topics, 1):
        question = question_gen.invoke({
            "topic": topic,
            "difficulty": "senior",
            "previous_questions": ", ".join(previous_questions) if previous_questions else "None"
        })

        print(f"\nQ{i} ({topic}): {question}")
        previous_questions.append(question[:50] + "...")

        answer = input("\nYour answer: ")
        print("-" * 30)

run_rag_interview()'''
import argparse
from rich.console import Console
from rich.panel import Panel
from rich.progress import Progress
from interview_coach import InterviewCoach

console = Console()

def run_cli():
    parser = argparse.ArgumentParser(description="AI Interview Coach")
    parser.add_argument("--job", "-j", help="Path to job description file")
    parser.add_argument("--type", "-t", default="technical", help="Interview type")
    parser.add_argument("--level", "-l", default="senior", help="Position level")
    parser.add_argument("--questions", "-q", type=int, default=5, help="Number of questions")
    args = parser.parse_args()

    console.print(Panel.fit(
        "[bold cyan]AI Interview Coach[/bold cyan]\n"
        "Practice technical interviews with AI feedback",
        border_style="cyan"
    ))

    # Initialize coach
    coach = InterviewCoach(
        job_description_path=args.job,
        interview_type=args.type,
        level=args.level
    )

    session_id = "cli_session"
    topics = ["Python", "system design", "algorithms", "best practices", "behavioral"]

    # Start interview
    welcome = coach.start_interview(session_id, topics[:args.questions])
    console.print(f"\n[bold green]Interviewer:[/bold green] {welcome}\n")

    while True:
        answer = console.input("[bold blue]You:[/bold blue] ")

        if answer.lower() in ['quit', 'exit', 'q']:
            console.print("[yellow]Interview ended early.[/yellow]")
            break

        result = coach.submit_answer(session_id, answer)

        # Show feedback
        feedback = result["feedback"]
        console.print(f"\n[dim]Score: {feedback.score}/10 - {feedback.understanding}[/dim]")

        if result["is_complete"]:
            # Generate and display report
            console.print("\n[bold]Generating your interview report...[/bold]\n")

            report = coach.generate_report(session_id)

            console.print(Panel(
                f"[bold]Overall Score: {report.overall_score}/10[/bold]\n"
                f"Recommendation: [cyan]{report.recommendation.upper()}[/cyan]\n\n"
                f"{report.summary}\n\n"
                f"[green]Strengths:[/green]\n" +
                "\n".join(f"  • {s}" for s in report.strengths) + "\n\n"
                f"[yellow]Areas to Improve:[/yellow]\n" +
                "\n".join(f"  • {a}" for a in report.areas_to_improve),
                title="Interview Report",
                border_style="green"
            ))
            break

        console.print(f"\n[bold green]Interviewer:[/bold green] {result['next_question']}\n")
        console.print(f"[dim]({result['questions_remaining']} questions remaining)[/dim]\n")

if __name__ == "__main__":
    run_cli()