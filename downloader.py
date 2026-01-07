from py_yt import VideosSearch;
import yt_dlp;

class Downloader:
    def __init__(self, pathUpload="songs", pathList="list.txt"):
        self.pathUpload = pathUpload;
        self.pathList = pathList;
    
    async def run(self):
        self.resolvePaths();
        await self.readList();
    
    def resolvePaths(self):
        print(f"- Write list path (default: {self.pathList}): ")
        newPath = input();
        if(newPath != ""):
            self.pathList = newPath;
        
        print(f"- Write path to upload songs (default: {self.pathUpload}): ")
        newPath = input();
        if(newPath != ""):
            self.pathUpload = newPath;
           

    async def readList(self):  
        try:
            with open(self.pathList) as f:
                for line in f:
                    data = line.rstrip()
                    await self.searchSong(data)
        except:
            print("Path to List invalid!")
            
    
    async def searchSong(self, name):
        print("Searching...");
        
        videosSearch = VideosSearch(name, limit=1);
        videosResult = await videosSearch.next();
        
        print("Done! " + videosResult["result"][0]["link"])
        await self.donwloadSong(videosResult["result"][0]["link"]);
   
   
    async def donwloadSong(self, link):
        print("Download...");
        
        ydl_opts = {
            'outtmpl': self.pathUpload + '/%(title)s.%(ext)s',
            'format': 'bestaudio/best',
            'postprocessors': [{
                'key': 'FFmpegExtractAudio',
                'preferredcodec': 'mp3',
                'preferredquality': '320'
            }],
            'remove_metadata': True,
            'keepvideo': False,
            'noplaylist': True
        }
        with yt_dlp.YoutubeDL(ydl_opts) as ydl: 
            error_code = ydl.download([link]);
            print(error_code);
        
        print("Done!");