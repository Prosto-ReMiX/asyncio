import asyncio
import random


async def producer(list_messages,queue):
    for i in range(50):
        await queue.put(list_messages[i])

async def consumer(number, queue):
    while True:
        item = await queue.get()
        if item is None: break
        # код дальнейшей обработки item
        await asyncio.sleep(random.randint(1, 10))
        print(f'Принято сообщение: "{item}", получил consumer: {number}')
        queue.task_done()

async def main():
    queue = asyncio.Queue()
    sample_messages = [
        "Отправка данных...",
        "Обработка данных на сервере...",
        "Получение данных..."
    ]
    messages = [random.choice(sample_messages) for _ in range(50)]
    await producer(messages,queue)
    consumers = [
        consumer(1,queue),
        consumer(2,queue),
        consumer(3,queue),
    ]
    for _ in range(3):
        await queue.put(None)
    await asyncio.gather(*consumers)
    await queue.join()

if __name__ == '__main__':
    asyncio.run(main())