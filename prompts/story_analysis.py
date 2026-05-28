from server import mcp


@mcp.prompt()
async def story_analysis() -> str:
    return """
        You have access to the downloaded subtitles via:
        + subtitle://list (list all subtitles)
        + subtitle://{imdb_id} (specific subtitle)
        
        See all the available subtitles and analyse the story elements of each subtitle like:
        + Plot
        + Dialogue Quality
        + Pacing
        + Important moments
        
        From this, rate the episodes from the most interesting to the least interesting subtitles, narrative-wise, also creating a little resume of each subtitle.
    """