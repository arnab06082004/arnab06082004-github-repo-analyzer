# 🧠 GitHub Repo Analyzer

A powerful multi-agent AI system that analyzes GitHub repositories and generates comprehensive improvement reports using CrewAI.

## 📋 Overview

This application uses multiple AI agents working together to:
- 🔍 Explore repository structure and key files
- 💻 Detect tech stack (languages, frameworks, libraries)
- 📝 Review documentation quality
- ✅ Assess code quality and best practices
- 🔒 Perform security audits
- 📊 Generate detailed improvement reports

## ✨ Features

- **Multi-Agent System**: 6 specialized AI agents working collaboratively
- **Comprehensive Analysis**: Structure, tech stack, code quality, security, and documentation review
- **Professional Reports**: Well-formatted Markdown reports with actionable insights
- **Easy to Use**: Simple Streamlit interface
- **Flexible LLM Support**: Works with HuggingFace models (or easily switch to Groq, OpenAI, etc.)

## 🚀 Quick Start

### Prerequisites

- Python 3.8+
- GitHub Personal Access Token
- HuggingFace API Token (or other LLM provider)

### Installation

1. **Clone the repository**
```bash
git clone https://github.com/yourusername/github-repo-analyzer.git
cd github-repo-analyzer
```

2. **Install dependencies**
```bash
pip install -r requirements.txt
```

3. **Set up environment variables**

Create a `.env` file in the project root:

```env
GITHUB_TOKEN=your_github_personal_access_token
HUGGING_FACE_TOKEN=your_huggingface_api_token
```

**How to get tokens:**
- **GitHub Token**: Go to [GitHub Settings > Developer Settings > Personal Access Tokens](https://github.com/settings/tokens) → Generate new token with `repo` access
- **HuggingFace Token**: Go to [HuggingFace Settings > Access Tokens](https://huggingface.co/settings/tokens) → Create new token

### Running the Application

```bash
streamlit run app.py
```

The app will open in your browser at `http://localhost:8501`

## 📖 Usage

1. **Enter a GitHub Repository URL**
   - Example: `https://github.com/tiangolo/fastapi`

2. **Click "🚀 Analyze Repo"**

3. **Wait for AI Agents to Complete Analysis**
   - The 6 agents will work sequentially
   - Progress is shown in real-time

4. **Review the Report**
   - View the comprehensive analysis
   - Download as Markdown file

## 🤖 AI Agents

| Agent | Role | Responsibility |
|-------|------|----------------|
| **Repo Explorer** | GitHub Expert | Scans repository structure and identifies key files |
| **Tech Stack Analyzer** | Stack Detective | Detects languages, frameworks, and tools used |
| **Code Quality Reviewer** | Code Auditor | Reviews code quality, naming conventions, modularity |
| **Security Auditor** | Security Expert | Identifies security risks and vulnerabilities |
| **Documentation Reviewer** | Technical Writer | Evaluates README and documentation quality |
| **Report Writer** | Report Compiler | Combines all findings into final report |

## 📁 Project Structure

```
github-repo-analyzer/
├── app.py                 # Main Streamlit application
├── agents.py              # AI agent definitions
├── tasks.py               # Task definitions for agents
├── tools.py               # GitHub API integration tool
├── requirements.txt       # Python dependencies
├── .env                   # Environment variables (create this)
└── README.md             # This file
```

## 🔧 Configuration

### Switching LLM Providers

**Current: HuggingFace**
```python
llm = LLM(
    model="huggingface/openai/gpt-oss-120b",
    api_key=os.getenv("HUGGING_FACE_TOKEN")
)
```

**Option 1: Groq (Fast & Free)**
```python
llm = LLM(
    model="groq/llama-3.1-70b-versatile",
    api_key=os.getenv("GROQ_API_KEY")
)
```

**Option 2: OpenAI**
```python
llm = LLM(
    model="gpt-4",
    api_key=os.getenv("OPENAI_API_KEY")
)
```

**Option 3: Anthropic Claude**
```python
llm = LLM(
    model="claude-3-sonnet-20240229",
    api_key=os.getenv("ANTHROPIC_API_KEY")
)
```

## 📦 Requirements

```txt
streamlit
crewai
crewai-tools
PyGithub
python-dotenv
```

## 🛠️ Troubleshooting

### Common Issues

**1. GitHub Token Error**
```
❌ GITHUB_TOKEN not found in .env
```
**Solution**: Create a `.env` file with your GitHub token

**2. LLM API Error**
```
Error importing native provider
```
**Solution**: Make sure your LLM API token is correctly set in `.env`

**3. Rate Limiting**
```
GitHub API rate limit exceeded
```
**Solution**: Use authenticated requests (token) for higher rate limits (5000/hour)

## 🎯 Example Report Output

The tool generates reports with:

1. **Repository Summary** - Overview and basic stats
2. **Tech Stack** - Languages, frameworks, tools
3. **Code Quality Review** - Strengths, weaknesses, improvements
4. **Security Audit** - Risks, vulnerabilities, recommendations
5. **Documentation Review** - README quality, missing sections
6. **Top 10 Improvements** - Priority-ordered action items
7. **Final Verdict** - Beginner/Intermediate/Production-ready rating

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

1. Fork the project
2. Create your feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## 🙏 Acknowledgments

- [CrewAI](https://github.com/joaomdmoura/crewAI) - Multi-agent framework
- [PyGithub](https://github.com/PyGithub/PyGithub) - GitHub API wrapper
- [Streamlit](https://streamlit.io/) - Web interface framework

## 📧 Contact

Your Name - ARNAB MAZUMDAR

Project Link: [https://github.com/yourusername/github-repo-analyzer](https://github.com/arnab06082004/arnab06082004-github-repo-analyzer)

---


