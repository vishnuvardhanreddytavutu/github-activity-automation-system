import random
from utils import load_config, load_state, save_state
from github_api import create_repository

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

print("GitHub Repo Created:", response.get("html_url"))

state["created_projects"].append(new_project)

save_state(state)