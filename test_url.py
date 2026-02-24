import httpx
import asyncio

async def fetch():
    headers = {'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36'}
    async with httpx.AsyncClient(headers=headers, timeout=60.0, follow_redirects=True) as client:
        try:
            r = await client.get('http://sifiriptvdns.com:80/playlist/Sifiriptv/AtesUmut2023/m3u')
            print('Status:', r.status_code)
            print('Len:', len(r.content))
        except Exception as e:
            print('Error:', repr(e))

asyncio.run(fetch())
