import os
import json
from datetime import datetime


EXPORT_FOLDER = "exports"


def generate_report():

    if not os.path.exists(EXPORT_FOLDER):
        print("No exports found")
        return


    report = {

        "tool": "TECHX-NET",
        "version": "2.0",
        "created": datetime.now().strftime(
            "%Y-%m-%d %H:%M:%S"
        ),

        "results": []

    }


    for file in os.listdir(EXPORT_FOLDER):

        path = os.path.join(
            EXPORT_FOLDER,
            file
        )

        try:

            if file.endswith(".json"):

                with open(path) as f:
                    data = json.load(f)


                report["results"].append({

                    "file": file,
                    "data": data

                })


            elif file.endswith(".txt"):

                with open(path) as f:
                    data = f.read()


                report["results"].append({

                    "file": file,
                    "data": data

                })


        except Exception as e:

            print(
                "Error reading",
                file,
                e
            )


    output = (
        f"exports/TECHX_REPORT_"
        f"{datetime.now().strftime('%Y%m%d_%H%M%S')}.json"
    )


    with open(output, "w") as f:

        json.dump(
            report,
            f,
            indent=4,
            default=str
        )


    print(
        "\nReport created:"
    )

    print(output)
