from py_yt import VideosSearch;
import asyncio;

async def procurar():
    videosSearch = VideosSearch('NoCopyrightSounds', limit=10, language='en', region='US');
    videosResult = await videosSearch.next();
    print(videosResult);
    
asyncio.run(procurar())