import asyncio
import time
import random

async def request(number_request, lead_time, sem):
    async with sem:
        await asyncio.sleep(lead_time)
        print(f"Номер запроса: {number_request}, время выполнения: {lead_time} сек")

async def main():
    sem = asyncio.Semaphore(5)
    tasks = [request(i, random.randint(1, 10), sem) for i in range(30)]
    start = time.perf_counter()
    await asyncio.gather(*tasks)
    end = time.perf_counter()
    print(f"Время выполнения: {end - start:.2f} сек")

if __name__ == '__main__':
    asyncio.run(main())
