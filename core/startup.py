import sys

from core.config import load


def startup():

    config = load()

    print("""
╔══════════════════════════════╗
║        TECHX-NET v2.0        ║
║ Professional Network Toolkit ║
╚══════════════════════════════╝
""")

    print(
        "Version:",
        config.get("version")
    )

    print(
        "Theme:",
        config.get("theme")
    )

    print(
        "Python:",
        sys.version.split()[0]
    )

    print()
