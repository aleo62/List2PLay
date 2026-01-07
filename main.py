from py_yt import VideosSearch;
import asyncio;
import yt_dlp

async def searchSong():
    print("Searching...");
    videosSearch = VideosSearch('Do I wanna Know?', limit=1);
    videosResult = await videosSearch.next();
    print("Done! " + videosResult["result"][0]["link"])
    await donwloadSong(videosResult["result"][0]["link"]);
    
async def donwloadSong(link):
    print("Donwload...");
    
    ydl_opts = {
        'format': 'bestaudio/best',
        'postprocessors': [{
            'key': 'FFmpegExtractAudio',
            'preferredcodec': 'mp3',
            'preferredquality': '320',
        }],
    }
    with yt_dlp.YoutubeDL(ydl_opts) as ydl: 
        error_code = ydl.download(link);
        print(error_code);
        
    print("Done!");
        
asyncio.run(searchSong())