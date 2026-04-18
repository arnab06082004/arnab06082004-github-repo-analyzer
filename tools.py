import os
from github import Github
from crewai.tools import tool


def get_github_tool(repo_url: str):
    """
    Creates a simple GitHub tool using PyGithub.
    Returns a tool that works with CrewAI agents.
    """
    repo_url = repo_url.strip()

    token = os.getenv("GITHUB_TOKEN")
    if not token:
        raise ValueError("❌ GITHUB_TOKEN not found in .env")

    # Extract owner/repo from URL
    repo_path = repo_url.replace("https://github.com/", "").replace(".git", "").strip("/")
    
    # Initialize PyGithub
    g = Github(token)
    
    try:
        repo = g.get_repo(repo_path)
    except Exception as e:
        raise ValueError(f"Could not access repository {repo_path}: {e}")
    
    # Create a simple tool function
    @tool("GitHub Repository Analyzer")
    def github_tool(action: str = "analyze") -> str:
        """
        Analyzes a GitHub repository and returns its structure, README, languages, and key configuration files.
        
        Args:
            action: The action to perform (default: "analyze")
        
        Returns:
            Repository analysis including structure, README content, languages used, and configuration files.
        """
        try:
            info = []
            
            # Basic repo info
            info.append(f"Repository: {repo.full_name}")
            info.append(f"Description: {repo.description or 'No description'}")
            info.append(f"Language: {repo.language or 'Not specified'}")
            info.append(f"Stars: {repo.stargazers_count}")
            info.append(f"Forks: {repo.forks_count}")
            info.append("")
            
            # File structure
            info.append("=== Repository Structure ===")
            try:
                contents = repo.get_contents("")
                for content in contents:
                    if content.type == "dir":
                        info.append(f"📁 {content.path}/")
                    else:
                        info.append(f"📄 {content.path}")
            except Exception as e:
                info.append(f"Could not fetch structure: {e}")
            info.append("")
            
            # README
            info.append("=== README Content ===")
            try:
                readme = repo.get_readme()
                readme_content = readme.decoded_content.decode('utf-8')
                info.append(readme_content[:2000])
            except:
                info.append("README.md not found")
            info.append("")
            
            # Languages
            info.append("=== Programming Languages ===")
            try:
                languages = repo.get_languages()
                for lang, bytes_count in languages.items():
                    info.append(f"- {lang}: {bytes_count} bytes")
            except:
                info.append("Could not fetch languages")
            info.append("")
            
            # Config files
            info.append("=== Key Configuration Files ===")
            config_files = ["requirements.txt", "package.json", "Dockerfile", "setup.py", "pom.xml", "build.gradle", ".gitignore"]
            for filename in config_files:
                try:
                    file_content = repo.get_contents(filename)
                    content = file_content.decoded_content.decode('utf-8')
                    info.append(f"\n--- {filename} ---")
                    info.append(content[:1000])
                except:
                    pass
            
            return "\n".join(info)
            
        except Exception as e:
            return f"Error analyzing repository: {str(e)}"
    
    return [github_tool]