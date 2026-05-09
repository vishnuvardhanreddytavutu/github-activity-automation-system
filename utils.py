import json
import yaml
import logging

def load_config():
    with open("config.yaml", "r") as file:
        return yaml.safe_load(file)

def load_state():
    with open("state.json", "r") as file:
        return json.load(file)

def save_state(state):
    with open("state.json", "w") as file:
        json.dump(state, file, indent=4)

def setup_logger():
    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s - %(levelname)s - %(message)s",
        handlers=[
            logging.FileHandler("logs/app.log"),
            logging.StreamHandler()
        ]
    )