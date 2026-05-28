import httpx

from main import HEADERS, BASE_URL, DATA_DIRECTORY
from server import mcp


@mcp.tool()
async def download_subtitle(imbd_id: str, file_id: str) -> dict:
    """
    Download a subtitle file via opensubtitles and save it as .srt

    :param file_id:
    :param imbd_id: To save the subtitle
    :return:
    """

    async def get_download_link(file_id: str) -> str:
        async with httpx.AsyncClient() as client:
            response = await client.post(
                f"{BASE_URL}/download",
                headers=HEADERS,
                json={"file_id": int(file_id)},
            )

            response.raise_for_status()
            response_data = response.json()
            return response_data["link"]

    async def download_subtitle(link: str) -> str:
        async with httpx.AsyncClient() as client:
            response = await client.get(link)
            response.raise_for_status()
            return response.text


    download_link = await get_download_link(file_id)
    subtitle = await download_subtitle(download_link)

    out_name = f"{imbd_id}.srt"
    out_path = DATA_DIRECTORY / out_name
    out_path.write_text(subtitle, encoding="utf-8")

    return {
        "imdb_id": imbd_id,
        "file_name": out_name,
        "subtitles": subtitle
    }

