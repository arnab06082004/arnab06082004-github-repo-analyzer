from crewai import Task


def create_tasks(
    repo_url: str,
    github_tool,
    github_repo_explorer_agent,
    tech_stack_checker_agent,
    code_quality_checker_agent,
    security_checks_agent,
    documentation_agent,
    report_writer_agent
):
    """
    Creates tasks dynamically.
    Only explorer_task uses github_tool.
    All other tasks depend on explorer_task via context.
    """

    explorer_task = Task(
        description=(
            f"Explore the GitHub repository: {repo_url}\n\n"
            "Your job:\n"
            "- Identify folder structure\n"
            "- Identify key files (README.md, requirements.txt, package.json, Dockerfile, etc.)\n"
            "- Mention if the structure looks clean or messy\n"
        ),
        expected_output=(
            "A short report with:\n"
            "1) Folder structure summary\n"
            "2) Important files found\n"
            "3) 2-3 improvement suggestions"
        ),
        tools=github_tool,
        agent=github_repo_explorer_agent
    )

    tech_stack_task = Task(
        description=(
            "Analyze the repository and detect:\n"
            "- Programming languages\n"
            "- Frameworks\n"
            "- Libraries\n"
            "- Tools\n"
            "Use files like README.md, requirements.txt, package.json, Dockerfile."
        ),
        expected_output="A clean tech stack report in 4-6 bullet points.",
        context=[explorer_task],
        agent=tech_stack_checker_agent
    )

    documentation_task = Task(
        description=(
            "Find and analyze README.md.\n"
            "If README.md exists:\n"
            "- Rate it\n"
            "- Mention missing sections\n"
            "- Suggest improvements\n\n"
            "If README.md does NOT exist:\n"
            "- Generate a complete professional README.md"
        ),
        expected_output=(
            "Either:\n"
            "- README review + improvement suggestions\n"
            "OR\n"
            "- A newly generated professional README.md"
        ),
        context=[explorer_task],
        agent=documentation_agent
    )

    code_quality_task = Task(
        description=(
            "Review the code quality of the repository.\n"
            "Focus on:\n"
            "- Naming conventions\n"
            "- Modularity\n"
            "- Clean code practices\n"
            "- Reusability\n"
            "- Maintainability\n"
            "Give practical improvement suggestions."
        ),
        expected_output=(
            "A report containing:\n"
            "1) Strengths (2-3 points)\n"
            "2) Weaknesses (2-3 points)\n"
            "3) Top 5 improvements"
        ),
        context=[explorer_task],
        agent=code_quality_checker_agent
    )

    security_task = Task(
        description=(
            "Audit the repository for security issues.\n"
            "Look for:\n"
            "- Hardcoded API keys / secrets\n"
            "- .env committed\n"
            "- Unsafe patterns\n"
            "- Dependency risks (basic)\n"
            "- Authentication / authorization risks (if applicable)\n"
            "If you are not sure, mention it clearly."
        ),
        expected_output=(
            "A security audit report with:\n"
            "1) Possible risks found\n"
            "2) Recommended fixes\n"
            "3) Best practices for the repo"
        ),
        context=[explorer_task],
        agent=security_checks_agent
    )

    final_report_task = Task(
        description=(
            "Create a final GitHub Repo Improvement Report.\n"
            "Merge all outputs into one clean report.\n\n"
            "The final report MUST include:\n"
            "1) Repo Summary\n"
            "2) Tech Stack\n"
            "3) Code Quality Review\n"
            "4) Security Review\n"
            "5) Documentation Review\n"
            "6) Top 10 Improvements (priority ordered)\n"
            "7) Final Verdict (Beginner/Intermediate/Production-ready)\n"
        ),
        expected_output="A well-formatted final report in Markdown.",
        agent=report_writer_agent,
        context=[
            explorer_task,
            tech_stack_task,
            documentation_task,
            code_quality_task,
            security_task
        ]
    )

    return (
        explorer_task,
        tech_stack_task,
        documentation_task,
        code_quality_task,
        security_task,
        final_report_task
    )
