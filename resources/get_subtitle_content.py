from pathlib import Path

from main import DATA_DIRECTORY
from server import mcp


@mcp.resource("subtitle://{imdb_id}")
async def get_subtitle_content(imdb_id: str) -> str:
    """
    Get the content from subtitle, downloaded from opensubtitles, by IMDB id.

    :param imdb_id: str
    :return: Subtitles
    """
    file_path = Path(f"{DATA_DIRECTORY}/{imdb_id}.srt")

    if not file_path.exists():
        raise Exception(f"File {file_path} doesn't exists")

    return file_path.read_text()