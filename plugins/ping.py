import subprocess
import platform
from core.exporter import save_txt
from core.logger import log

name = "Ping Test"
description = "Check host response time"
version = "1.1"


def run():

    print("\n=== PING TEST ===")

    host = input("Host: ")

    if platform.system().lower() == "windows":
        command = ["ping", "-n", "4", host]
    else:
        command = ["ping", "-c", "4", host]


    try:

        result = subprocess.run(
            command,
            capture_output=True,
            text=True
        )

        output = result.stdout

        print(output)


        file = save_txt(
            "ping_test",
            output
        )

        log(
            f"Ping test completed: {host}"
        )

        print(
            "Report saved:",
            file
        )


    except Exception as e:

        log(
            f"Ping error: {e}"
        )

        print(
            "Error:",
            e
        )
