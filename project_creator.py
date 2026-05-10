import random
from utils import load_config, load_state, save_state

from github_api import (
    create_repository,
    create_or_update_file
)

config = load_config()
state = load_state()

projects = config["project_creator"]["project_names"]

available_projects = [
    p for p in projects
    if p not in state["created_projects"]
]

if not available_projects:
    print("No new projects available")
    exit()

new_project = random.choice(available_projects)

print("Creating Project:", new_project)

response = create_repository(new_project)

repo_data = response.json()
print(repo_data)

owner = repo_data["owner"]["login"]
repo_name = repo_data["name"]

readme_content = f"# {repo_name}\n\nGenerated automatically."

gitignore_content = "__pycache__/\n.env\nvenv/"

starter_code = "print('Hello from generated project')"

create_or_update_file(
    owner,
    repo_name,
    "README.md",
    readme_content,
    "Add README"
)

create_or_update_file(
    owner,
    repo_name,
    ".gitignore",
    gitignore_content,
    "Add gitignore"
)

create_or_update_file(
    owner,
    repo_name,
    "main.py",
    starter_code,
    "Add starter file"
)

print("GitHub Repo Created:", repo_data.get("html_url"))

state["created_projects"].append(new_project)

save_state(state)