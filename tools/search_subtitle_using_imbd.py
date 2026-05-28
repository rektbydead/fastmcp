from typing import Any

import httpx

from main import BASE_URL, HEADERS
from server import mcp

MAX_PAGE_SEARCH_LIMIT = 2
MAX_PER_PAGE = 5


@mcp.tool()
async def search_by_imdb(imdb_id: str, language: str = "en") -> dict[str, Any]:
    """
    Search subtitles by IMDB ID.
    :param imdb_id: e.g. 'tt0111161' or '0111161'
    :param language: ISO 639-1 code
    :return:
    """

    async def obtain_subtitle(imdb_id: str, language: str = "en", page: int = 1) -> Any:
        async with httpx.AsyncClient() as client:
            response = await client.get(
                f"{BASE_URL}/subtitles/",
                headers=HEADERS,
                params={"imdb_id": imdb_id, "languages": language, "page": page, "per_page": MAX_PER_PAGE},
            )

            response.raise_for_status()
            return response.json()

    page = 1
    subtitle_list = []

    while page < MAX_PAGE_SEARCH_LIMIT:
        response_data = await obtain_subtitle(imdb_id, language, page)

        for subtitle in response_data.get("data", []):
            attributes = subtitle.get("attributes", {})

            files = attributes.get("files", [])
            file_id = files[0].get("file_id") if files else None
            file_name = files[0].get("file_name") if files else None

            subtitle_list.append({
                "subtitle_id": subtitle.get("id", None),
                "file_id": file_id,
                "file_name": file_name,
                "download_count": attributes.get("download_count", None),
                "rating_count": attributes.get("rating_count", None),
                "from_trusted": attributes.get("from_trusted", None),
                "votes": attributes.get("votes", None),
                "language": attributes.get("language", None),
                "url": attributes.get('url', None),
                "upload_date": attributes.get('upload_date', None),
            })

        if response_data.get("total_pages", 0) <= page:
            break

        page += 1

    return {
        "imdb_id": imdb_id,
        "language": language,
        "subtitles": subtitle_list,
        "pages_searched": page,
    }
