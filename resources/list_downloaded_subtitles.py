from pathlib import Path

from main import DATA_DIRECTORY
from server import mcp


@mcp.resource("subtitle://list")
async def list_downloaded_subtitles() -> list[str]:
    """List all downloaded subtitle files"""
    files = list(Path(DATA_DIRECTORY).glob("*.srt"))
    return [f.stem for f in files]