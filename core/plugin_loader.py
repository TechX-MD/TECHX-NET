import os
import importlib

PLUGIN_FOLDER = "plugins"

def load_plugins():
    plugins = []

    if not os.path.exists(PLUGIN_FOLDER):
        os.makedirs(PLUGIN_FOLDER)

    for file in os.listdir(PLUGIN_FOLDER):
        if file.endswith(".py") and file != "__init__.py":
            name = file[:-3]

            try:
                module = importlib.import_module(
                    f"plugins.{name}"
                )
                plugins.append(module)

            except Exception as e:
                print(f"Plugin error {name}: {e}")

    return plugins


def list_plugins():
    return [
        f[:-3]
        for f in os.listdir(PLUGIN_FOLDER)
        if f.endswith(".py")
        and f != "__init__.py"
    ]
