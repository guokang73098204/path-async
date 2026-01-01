import asyncio
import time
import aiohttp
import requests
from icecream import ic

def sync_requests():
    print("making slow requests...")

    urls = [
        "https://httpbin.org/delay/1",
        "https://httpbin.org/delay/1",
        "https://httpbin.org/delay/1",                
    ]

    start = time.time()

    for i, url in enumerate(urls):
        ic(f"request {i+1}: starting")
        r = requests.get(url, verify=False)
        ic(f"request {i+1}: done")

    total = time.time() - start
    ic(f"Total time: {round(total, 1)} seconds")
    print()

async def async_requests():
    print("making fast requests...")

    urls = [
        "https://httpbin.org/delay/1",
        "https://httpbin.org/delay/1",
        "https://httpbin.org/delay/1",                
    ]

    async def get_url(sesssion, url, num):
        ic(f"Request {num} starting")

        async with sesssion.get(url) as response:
            await response.text()
            ic(f"request {num} done!")


    start = time.time()

    async with aiohttp.ClientSession() as session:
        tasks = [get_url(session, url, i+1) for i,url in enumerate(urls)]
        await asyncio.gather(*tasks)
        
    total = time.time() - start
    ic(f"Total time: {round(total, 1)} seconds")
    print()

# async def async_starter():
#     print("basic starter example")

#     async def do_work(name: str, secs: int) -> str:
#         ic(f"{name} starting")
#         await asyncio.sleep(1)
#         ic(f"{name} finished")

#     task1 = asyncio.create_task(do_work("like", 2))
#     task2 = asyncio.create_task(do_work("Comment", 1))
#     task3 = asyncio.create_task(do_work("Subscribe", 1.5))

#     results = await asyncio.gather(task1, task2, task3)
#     ic(f"Results: {results}")
#     print()

async def main():
    sync_requests()

    # await async_starter()
    await async_requests()


if __name__ == "__main__":
    asyncio.run(main())
    