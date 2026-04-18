import httpx

async def get_artwork(external_id: int):
    async with httpx.AsyncClient() as client:
        response = await client.get(f"https://api.artic.edu/api/v1/artworks/{external_id}")
        if response.status_code == 200:
            return response.json()["data"]["title"]
        else:
            return None
        