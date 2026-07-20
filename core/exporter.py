import os
import json
import csv
from datetime import datetime


EXPORT_FOLDER = "exports"


def create_folder():

    if not os.path.exists(EXPORT_FOLDER):
        os.makedirs(EXPORT_FOLDER)


def timestamp():

    return datetime.now().strftime(
        "%Y-%m-%d_%H-%M-%S"
    )


def save_txt(tool, data):

    create_folder()

    file = f"{EXPORT_FOLDER}/{tool}_{timestamp()}.txt"

    with open(file, "w") as f:
        f.write(str(data))

    return file


def save_json(tool, data):

    create_folder()

    file = f"{EXPORT_FOLDER}/{tool}_{timestamp()}.json"

    with open(file, "w") as f:
        json.dump(
            data,
            f,
            indent=4,
            default=str
        )

    return file


def save_csv(tool, data):

    create_folder()

    file = f"{EXPORT_FOLDER}/{tool}_{timestamp()}.csv"

    with open(file, "w", newline="") as f:

        writer = csv.writer(f)

        if isinstance(data, dict):

            writer.writerow(
                ["Key", "Value"]
            )

            for key, value in data.items():
                writer.writerow(
                    [key, value]
                )

        else:

            writer.writerow(
                ["Data"]
            )

            writer.writerow(
                [data]
            )

    return file
