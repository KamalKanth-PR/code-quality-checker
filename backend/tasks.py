from crewai import Task


def review_task(agent, code):
    return Task(
        description=f"Review the following code:\n\n{code}",
        agent=agent,
        expected_output="Detailed feedback on code quality"
    )


def bug_task(agent, code):
    return Task(
        description=f"Find bugs in the following code:\n\n{code}",
        agent=agent,
        expected_output="List of bugs and issues"
    )
