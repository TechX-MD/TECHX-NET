import whois
from core.exporter import save_json
from core.logger import log

name = "WHOIS Lookup"
description = "Domain registration information"
version = "1.1"


def run():

    print("\n=== WHOIS LOOKUP ===")

    domain = input("Domain: ")

    try:

        data = whois.whois(domain)


        result = {

            "Domain":
            data.domain_name,

            "Registrar":
            data.registrar,

            "Created":
            data.creation_date,

            "Expires":
            data.expiration_date,

            "Name Servers":
            data.name_servers,

            "Status":
            data.status

        }


        for key, value in result.items():

            print(
                f"{key}: {value}"
            )


        file = save_json(
            "whois",
            result
        )


        log(
            f"WHOIS lookup completed: {domain}"
        )


        print(
            "\nReport saved:",
            file
        )


    except Exception as e:

        log(
            f"WHOIS error {domain}: {e}"
        )

        print(
            "Error:",
            e
        )
