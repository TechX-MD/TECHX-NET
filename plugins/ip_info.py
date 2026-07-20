import requests
from core.exporter import save_json

name = "IP Information"
description = "Get public IP information"
version = "1.1"


def run():

    print("\n=== IP INFORMATION ===")

    apis = [
        "https://ipapi.co/json/",
        "https://ipwho.is/"
    ]

    for api in apis:

        try:

            response = requests.get(
                api,
                timeout=10,
                headers={
                    "User-Agent": "TECHX-NET"
                }
            )

            data = response.json()

            if "ip" in data:

                result = {
                    "IP": data.get("ip"),
                    "Country": data.get("country_name") or data.get("country"),
                    "City": data.get("city"),
                    "Region": data.get("region"),
                    "ISP": data.get("org") or data.get("connection", {}).get("isp"),
                    "Timezone": data.get("timezone")
                }

                for key, value in result.items():
                    print(f"{key}: {value}")


                file = save_json(
                    "ip_info",
                    result
                )

                print(
                    "\nReport saved:",
                    file
                )

                return


        except Exception:
            continue


    print("Unable to get IP information")
