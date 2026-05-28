from server import mcp


@mcp.prompt()
async def story_timestamp_organizer() -> str:
    return """
        You have access to the downloaded subtitles via:
        + subtitle://list (list all subtitles)
        + subtitle://{imdb_id} (specific subtitle)

        See all the available subtitles and analyse the story elements of each subtitle like:
        + Plot
        + Dialogue Quality
        + Pacing
        + Important moments
        + History
        
        From this, divide the subtitles into different and logical parts that follow the narrative of the story. 
        Keep in mind, that you should provide timestamps and a title for each part.
    """