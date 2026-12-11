import asyncio
import random


async def producer(list_messages,queue):
    for i in range(50):
        await queue.put(list_messages[i])

async def consumer(number, queue):
    while True:
        item = await queue.get()
        if item is None:
            queue.task_done()
            break
        # код дальнейшей обработки item
        await asyncio.sleep(random.randint(1, 10))
        print(f'Принято сообщение: "{item}", получил consumer: {number}')
        queue.task_done()

async def main():
    queue = asyncio.Queue(5)
    sample_messages = [
        "Отправка данных...",
        "Обработка данных на сервере...",
        "Получение данных..."
    ]
    messages = [random.choice(sample_messages) for _ in range(50)]
    consumers = [
        asyncio.create_task(consumer(1, queue)),
        asyncio.create_task(consumer(2, queue)),
        asyncio.create_task(consumer(3, queue)),
    ]
    await producer(messages,queue)
    for _ in range(3):
        await queue.put(None)
    await queue.join()
    for consumer_f in consumers:
        consumer_f.cancel()
    await asyncio.gather(*consumers, return_exceptions=True)

if __name__ == '__main__':
    asyncio.run(main())