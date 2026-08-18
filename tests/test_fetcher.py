import pytest

from favrecon.fetcher import fetch_favicon


@pytest.mark.asyncio
async def test_fetch_favicon_invalid_url():
    import httpx
    async with httpx.AsyncClient(verify=False) as client:
        result = await fetch_favicon("https://thisdomaindoesnotexist12345.com", client)
        assert result is None
