import importlib
import os
import pkgutil
from pathlib import Path

from server import mcp

BASE_DIR = Path(__file__).resolve().parent
DATA_DIRECTORY = BASE_DIR / "data"
os.makedirs(DATA_DIRECTORY, exist_ok=True)

HEADERS = {
    "Api-Key": "oR2FNC3nI7L5ZOXQZVmcxfW11Ofxsgaj",
    "User-Agent": "SubtitleMCP/1.0",
    "Content-Type": "application/json",
}

BASE_URL = "https://api.opensubtitles.com/api/v1"


def auto_register_tools():
    mcp_action_directories = ['prompts', 'resources', 'tools']

    for directory in mcp_action_directories:
        package = importlib.import_module(directory)

        for _, module_name, _ in pkgutil.iter_modules(package.__path__):
            importlib.import_module(f"{package.__name__}.{module_name}")


auto_register_tools()

if __name__ == "__main__":
    mcp.run(transport="stdio")
