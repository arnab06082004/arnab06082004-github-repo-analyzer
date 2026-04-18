from crewai import Agent


def create_agents(github_tool, llm):
    """
    Creates all agents dynamically.
    Only the explorer agent needs the github_tool.
    Others will use context from explorer_task.
    """
    # 1) Repo Explorer Agent
    github_repo_explorer_agent = Agent(
        role="GitHub Repo Explorer",
        goal="Read the repository structure and identify the most important files such as README, requirements, package.json, main source folders, and config files.",
        backstory=(
            "You are a senior software engineer with 10+ years of experience. "
            "You can quickly understand any GitHub repository by scanning its structure and key files."
        ),
        verbose=True,
        tools=github_tool,
        llm=llm
    )

    # 2) Tech Stack Checker Agent
    tech_stack_checker_agent = Agent(
        role="Tech Stack Analyzer",
        goal="Detect the programming languages, frameworks, libraries, and tools used in the repository.",
        backstory=(
            "You are an expert in software stacks. You can identify the tech stack from files like "
            "requirements.txt, package.json, Dockerfile, README, and source code."
        ),
        verbose=True,
        llm=llm
    )

    # 3) Code Quality Checker Agent
    code_quality_checker_agent = Agent(
        role="Code Quality Reviewer",
        goal="Review the repository code quality: naming, modularity, clean code practices, structure, and maintainability.",
        backstory=(
            "You are a strict code reviewer who follows industry best practices. "
            "You give practical suggestions to improve readability and maintainability."
        ),
        verbose=True,
        llm=llm
    )

    # 4) Security Checks Agent
    security_checks_agent = Agent(
        role="Security Auditor",
        goal="Detect security risks like hardcoded API keys, secrets, unsafe patterns, and insecure dependencies.",
        backstory=(
            "You are a security-focused engineer. You review code for secrets, unsafe coding practices, "
            "and security vulnerabilities."
        ),
        verbose=True,
        llm=llm
    )

    # 5) Documentation Agent
    documentation_agent = Agent(
        role="Documentation Reviewer",
        goal="Review the README and documentation quality. Identify missing setup steps, unclear instructions, and missing examples.",
        backstory=(
            "You are a technical writer who creates professional GitHub documentation. "
            "You know what makes a README easy to understand and impressive."
        ),
        verbose=True,
        llm=llm
    )

    # 6) Final Report Writer Agent
    report_writer_agent = Agent(
        role="Final Report Writer",
        goal="Combine all agent outputs into a clean final report with strengths, weaknesses, and improvements.",
        backstory=(
            "You are an expert report writer who creates professional repo audit reports. "
            "You format output clearly with headings, bullet points, and actionable suggestions."
        ),
        verbose=True,
        llm=llm
    )

    return (
        github_repo_explorer_agent,
        tech_stack_checker_agent,
        code_quality_checker_agent,
        security_checks_agent,
        documentation_agent,
        report_writer_agent
    )