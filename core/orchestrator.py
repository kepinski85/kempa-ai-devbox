from crewai import Task, Crew
from agents.mentor import mentor
from agents.builder import builder
from agents.reviewer import reviewer


def run_session(user_goal, user_code=None):
    tasks = []

    mentor_task = Task(
        description=f"""
User wants to: {user_goal}

Explain the topic simply and give a small practical task.
""",
        expected_output="Explanation + small task for the user",
        agent=mentor
    )
    tasks.append(mentor_task)

    builder_task = Task(
        description=f"""
Based on this goal: {user_goal}

Suggest how to start the implementation.
Give partial code and guidance.
""",
        expected_output="Step-by-step plan + partial code",
        agent=builder
    )
    tasks.append(builder_task)

    if user_code:
        reviewer_task = Task(
            description=f"""
Review this code:

{user_code}
""",
            expected_output="Feedback + improvements + explanation",
            agent=reviewer
        )
        tasks.append(reviewer_task)

    crew = Crew(
        agents=[mentor, builder, reviewer],
        tasks=tasks
    )

    return crew.kickoff()