from downloader import Downloader;
import asyncio;

async def main():
    app = Downloader()
    await app.run() 

if __name__ == "__main__":
    asyncio.run(main())