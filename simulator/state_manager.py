import json
import os

STATE_FILE = "simulator/enterprise_state.json"


def load_state(default_databases):

    if os.path.exists(STATE_FILE):

        with open(STATE_FILE, "r") as f:

            return json.load(f)

    save_state(default_databases)

    return default_databases


def save_state(databases):

    with open(STATE_FILE, "w") as f:

        json.dump(databases, f, indent=4)