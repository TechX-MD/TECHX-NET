from rich.console import Console
from core.plugin_loader import load_plugins
from core.settings import settings_menu

console = Console()


def plugin_menu():

    while True:

        plugins = load_plugins()

        console.print("\n=== TECHX-NET PLUGINS ===")

        for index, plugin in enumerate(plugins, start=1):
            console.print(
                f"[{index}] {plugin.name}"
            )

        console.print("[0] Back")

        choice = input(
            "\nPlugin > "
        )


        if choice == "0":
            break


        try:

            plugin = plugins[int(choice)-1]

            if hasattr(plugin, "run"):
                plugin.run()


        except Exception as e:

            console.print(
                f"Error: {e}"
            )



def main_menu():

    while True:

        console.print("""
╔════════════════════════════╗
║       TECHX-NET v2.0       ║
╠════════════════════════════╣
║ [1] Plugins                ║
║ [2] Settings               ║
║ [3] Generate Report        ║
║ [4] View Logs              ║
║ [0] Exit                   ║
╚════════════════════════════╝
""")


        choice = input(
            "TECHX-NET > "
        )


        if choice == "1":

            plugin_menu()


        elif choice == "2":

            settings_menu()


        elif choice == "3":

            try:

                from core.report import generate_report

                generate_report()

            except Exception as e:

                print(
                    "Report error:",
                    e
                )


        elif choice == "4":

            try:

                with open(
                    "logs/techx.log"
                ) as f:

                    print(
                        f.read()
                    )

            except FileNotFoundError:

                print(
                    "No logs found"
                )


        elif choice == "0":

            print(
                "Goodbye!"
            )

            break


        else:

            print(
                "Invalid option"
            )
