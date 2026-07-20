import json
from core.config import load, save


def show_settings():

    config = load()

    print("\n=== CURRENT SETTINGS ===")

    for key, value in config.items():
        print(f"{key}: {value}")


def change_theme():

    config = load()

    print("""
=== THEMES ===
1. neon
2. matrix
3. dark
4. light
""")

    choice = input("Theme: ")

    themes = {
        "1": "neon",
        "2": "matrix",
        "3": "dark",
        "4": "light"
    }

    if choice in themes:

        config["theme"] = themes[choice]

        save(config)

        print(
            "Theme changed to:",
            themes[choice]
        )

    else:
        print("Invalid theme")


def toggle_logging():

    config = load()

    config["logging"] = not config.get(
        "logging",
        True
    )

    save(config)

    print(
        "Logging:",
        config["logging"]
    )


def settings_menu():

    while True:

        print("""
=== SETTINGS ===

[1] View Configuration
[2] Change Theme
[3] Toggle Logging
[0] Back
""")

        choice = input(
            "Settings > "
        )


        if choice == "1":
            show_settings()

        elif choice == "2":
            change_theme()

        elif choice == "3":
            toggle_logging()

        elif choice == "0":
            break

        else:
            print("Invalid option")
