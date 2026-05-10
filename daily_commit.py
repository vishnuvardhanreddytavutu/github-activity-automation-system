import random
import logging
import argparse
from datetime import date
from utils import load_config, load_state, save_state, setup_logger
from github_api import get_repositories, create_or_update_file

setup_logger()

config = load_config()
state = load_state()

today = str(date.today())

parser = argparse.ArgumentParser()

parser.add_argument(
    "--force",
    action="store_true"
)

args = parser.parse_args()

if config["kill_switch"]:
    logging.error("Kill switch enabled")
    exit()
    
 
    
if state["last_run_date"] == today and not args.force:
    logging.info("Already executed today")
    exit()

repos = get_repositories()

filtered_repos = [
    repo for repo in repos
    if not repo["fork"] and not repo["archived"]
]
last_repo = state.get("last_repo")

available_repos = [
    repo for repo in filtered_repos
    if repo["name"] != last_repo
]

if not available_repos:
    available_repos = filtered_repos

selected_repo = random.choice(available_repos)

repo_name = selected_repo["name"]
owner = selected_repo["owner"]["login"]

logging.info(f"Selected Repo: {repo_name}")

commit_count = random.randint(
    config["daily_commit"]["min_commits"],
    config["daily_commit"]["max_commits"]
)

for i in range(commit_count):

    commit_message = random.choice(
    config["daily_commit"]["commit_messages"]
)

    content = f"Updated on {today} - commit {i+1}"

    response = create_or_update_file(
        owner,
        repo_name,
        ".contributions",
        content,
        commit_message
    )

logging.info(f"Commit {i+1} Created Successfully")

state["last_run_date"] = today
state["last_repo"] = repo_name

save_state(state)