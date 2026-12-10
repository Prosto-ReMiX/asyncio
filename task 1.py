import asyncio
import time
import random

def random_int():
    return random.randint(1, 3)

async def get_info(delay):
    print("Получение информации о пользователе...")
    await asyncio.sleep(delay)

async def get_list_products(delay):
    print("Получение списка продуктов...")
    await asyncio.sleep(delay)

async def get_list_orders(delay):
    print("Получение списка заказов...")
    await asyncio.sleep(delay)

async def main():
    start = time.perf_counter()
    await get_info(random_int())
    await get_list_products(random_int())
    await get_list_orders(random_int())
    end = time.perf_counter()
    print(f"Последовательное выполнение: {end-start:.2f} сек")

    start = time.perf_counter()
    tasks = [
        get_info(random_int()),
        get_list_products(random_int()),
        get_list_orders(random_int()),
    ]
    await asyncio.gather(*tasks)
    end = time.perf_counter()
    print(f"Паралелльное выполнение: {end - start:.2f} сек")

if __name__ == '__main__':
    asyncio.run(main())