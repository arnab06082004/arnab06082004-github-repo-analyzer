import os
os.environ["CREWAI_TELEMETRY_ENABLED"] = "false"

import streamlit as st
from crewai import Crew,LLM
from dotenv import load_dotenv


from tools import get_github_tool
from agents import create_agents
from tasks import create_tasks
load_dotenv()

os.environ['GROQ_API_KEY'] = os.getenv('GROQ_API_KEY')
llm = LLM(
    model="huggingface/openai/gpt-oss-120b",
    api_key=os.getenv("HUGGING_FACE_TOKEN")
)


st.set_page_config(page_title="RepoRadar AI", page_icon="🧠", layout="wide")

st.title("🧠 Github Repo Analyzer")
st.write("### GitHub Repo Analyzer + Improvement Report (Multi-Agent using CrewAI)")

repo_url = st.text_input(
    "🔗 Enter GitHub Repo URL",
    placeholder="https://github.com/tiangolo/fastapi"
)

if st.button("🚀 Analyze Repo"):

    if not repo_url.strip():
        st.error("❌ Please enter a GitHub repository URL.")
        st.stop()

    # 1) Create GitHub Tool
    try:
        github_tool = get_github_tool(repo_url)
    except Exception as e:
        st.error(f"❌ Invalid GitHub URL: {e}")
        st.stop()

    # 2) Create Agents (pass llm here!)
    (
        github_repo_explorer_agent,
        tech_stack_checker_agent,
        code_quality_checker_agent,
        security_checks_agent,
        documentation_agent,
        report_writer_agent
    ) = create_agents(github_tool, llm)

    # 3) Create Tasks
    (
        explorer_task,
        tech_stack_task,
        documentation_task,
        code_quality_task,
        security_task,
        final_report_task
    ) = create_tasks(
        repo_url,
        github_tool,
        github_repo_explorer_agent,
        tech_stack_checker_agent,
        code_quality_checker_agent,
        security_checks_agent,
        documentation_agent,
        report_writer_agent
    )

    # 4) Create Crew
    crew = Crew(
        agents=[
            github_repo_explorer_agent,
            tech_stack_checker_agent,
            documentation_agent,
            code_quality_checker_agent,
            security_checks_agent,
            report_writer_agent
        ],
        tasks=[
            explorer_task,
            tech_stack_task,
            documentation_task,
            code_quality_task,
            security_task,
            final_report_task
        ],
        verbose=True
    )

    # 5) Run Crew
    with st.spinner("🤖 Agents are working... Please wait..."):
        result = crew.kickoff()

    st.success("✅ Analysis Completed!")

    st.subheader("📌 Final Repo Improvement Report")
    st.markdown(str(result))

    st.download_button(
        label="⬇️ Download Report",
        data=str(result),
        file_name="repo_report.md",
        mime="text/markdown"
    )