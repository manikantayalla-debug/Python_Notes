#imported asyncio module
import asyncio

#created an asynchronous function table
async def table(n):
    for i in range(1,11):
        print(f"{n} X {i} = {n*i}")

#created an asynchronous function to call all 3 table coroutines concurrently
async def main():
    #waiting till all coroutines complete execution
    await asyncio.gather(
        table(2),
        table(3),
        table(5)
    )

#running the main asynchronous function
asyncio.run(main())