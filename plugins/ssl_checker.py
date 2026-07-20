import ssl
import socket
from datetime import datetime
from core.exporter import save_json
from core.logger import log

name = "SSL Checker"
description = "Check SSL certificate information"
version = "1.1"


def run():

    print("\n=== SSL CERTIFICATE CHECKER ===")

    host = input("Domain: ")

    host = host.replace(
        "https://",
        ""
    ).replace(
        "http://",
        ""
    ).strip("/")


    try:

        context = ssl.create_default_context()

        with socket.create_connection(
            (host, 443),
            timeout=10
        ) as sock:

            with context.wrap_socket(
                sock,
                server_hostname=host
            ) as ssock:

                cert = ssock.getpeercert()


        issuer = dict(
            x[0]
            for x in cert["issuer"]
        )


        expiry = datetime.strptime(
            cert["notAfter"],
            "%b %d %H:%M:%S %Y %Z"
        )

        days = (
            expiry -
            datetime.utcnow()
        ).days


        result = {

            "Domain": host,

            "Issuer":
            issuer.get(
                "organizationName"
            ),

            "Valid From":
            cert["notBefore"],

            "Expires":
            cert["notAfter"],

            "Days Remaining":
            days

        }


        for key, value in result.items():

            print(
                f"{key}: {value}"
            )


        file = save_json(
            "ssl_checker",
            result
        )


        log(
            f"SSL check completed: {host}"
        )


        print(
            "\nReport saved:",
            file
        )


    except Exception as e:

        log(
            f"SSL error {host}: {e}"
        )

        print(
            "Error:",
            e
        )
