import os
import requests
from dotenv import load_dotenv

load_dotenv()

TOKEN = os.getenv("GITHUB_TOKEN")
if not TOKEN:
    raise Exception(
        "GitHub token not found in .env file"
    )

HEADERS = {
    "Authorization": f"token {TOKEN}",
    "Accept": "application/vnd.github+json"
}

BASE_URL = "https://api.github.com"

def get_repositories():
    response = requests.get(
        f"{BASE_URL}/user/repos",
        headers=HEADERS
    )

    return response.json()





def create_repository(repo_name):
    data = {
        "name": repo_name,
        "private": False
    }

    response = requests.post(
        f"{BASE_URL}/user/repos",
        headers=HEADERS,
        json=data
    )

    if response.status_code not in [200, 201]:
        print("Repository creation failed.")
        print(response.json())

    return response




import base64

def create_or_update_file(owner, repo, path, content, message):
    url = f"{BASE_URL}/repos/{owner}/{repo}/contents/{path}"

    get_response = requests.get(url, headers=HEADERS)

    sha = None

    if get_response.status_code == 200:
        sha = get_response.json()["sha"]

    data = {
        "message": message,
        "content": base64.b64encode(content.encode()).decode()
    }

    if sha:
        data["sha"] = sha

    response = requests.put(
        url,
        headers=HEADERS,
        json=data
    )

    return response.json()






import base64

def create_or_update_file(owner, repo, path, content, message):
    url = f"{BASE_URL}/repos/{owner}/{repo}/contents/{path}"

    get_response = requests.get(url, headers=HEADERS)

    sha = None

    if get_response.status_code == 200:
        sha = get_response.json()["sha"]

    data = {
        "message": message,
        "content": base64.b64encode(content.encode()).decode()
    }

    if sha:
        data["sha"] = sha

    response = requests.put(
        url,
        headers=HEADERS,
        json=data
    )

    return response.json()