import json
import os


CONFIG_FILE = "config/config.json"


DEFAULT_CONFIG = {
    "tool_name": "TECHX-NET",
    "version": "2.0.0",
    "theme": "neon",
    "logging": True
}


def repair():

    os.makedirs(
        "config",
        exist_ok=True
    )

    with open(CONFIG_FILE, "w") as file:
        json.dump(
            DEFAULT_CONFIG,
            file,
            indent=4
        )


def load():

    try:

        if not os.path.exists(CONFIG_FILE):

            repair()

        with open(CONFIG_FILE, "r") as file:

            data = json.load(file)

        if not isinstance(data, dict):

            repair()
            return DEFAULT_CONFIG

        return data


    except Exception:

        repair()

        return DEFAULT_CONFIG



def save(data):

    os.makedirs(
        "config",
        exist_ok=True
    )

    with open(CONFIG_FILE, "w") as file:

        json.dump(
            data,
            file,
            indent=4
        )
