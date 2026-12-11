import asyncio

async def timer1():
    while True:
        print("Обновление...")
        await asyncio.sleep(1)

async def timer2():
    while True:
        print("Чтение...")
        await asyncio.sleep(2)

async def timer3():
    while True:
        print("Запись...")
        await asyncio.sleep(3)

async def main():
    task1 = asyncio.create_task(timer1())
    task2 = asyncio.create_task(timer2())
    task3 = asyncio.create_task(timer3())
    await asyncio.sleep(10)
    task1.cancel()
    task2.cancel()
    task3.cancel()
    await asyncio.gather(task1, task2, task3, return_exceptions=True)

if __name__ == '__main__':
    asyncio.run(main())