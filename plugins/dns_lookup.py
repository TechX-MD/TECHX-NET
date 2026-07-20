import dns.resolver
from core.exporter import save_json

name = "DNS Lookup"
description = "DNS record lookup"
version = "1.1"


def get_resolver():

    resolver = dns.resolver.Resolver(
        configure=False
    )

    resolver.nameservers = [
        "8.8.8.8",
        "1.1.1.1"
    ]

    return resolver


def lookup(domain, record):

    try:

        resolver = get_resolver()

        answers = resolver.resolve(
            domain,
            record
        )

        return [
            str(answer)
            for answer in answers
        ]

    except Exception as e:
        return [
            f"Error: {e}"
        ]


def run():

    print("\n=== DNS LOOKUP ===")

    domain = input("Domain: ")

    result = {}

    for record in [
        "A",
        "AAAA",
        "MX",
        "NS",
        "TXT"
    ]:

        print(f"\n[{record}]")

        records = lookup(
            domain,
            record
        )

        result[record] = records

        for item in records:
            print(item)


    file = save_json(
        "dns_lookup",
        result
    )

    print(
        "\nReport saved:",
        file
    )
