#imported asyncio module
import asyncio

#created an asynchronous function
async def add(a,b):
    #suspended coroutine for 1 sec before returning sum of a , b
    await asyncio.sleep(1)
    return a + b

#created an asynchronous function to call 2 add coroutines concurrently
async def main():

#Storing returned values in result and waiting till all 2 add coroutines return values
    results = await asyncio.gather(
        add(4,4),
        add(5,5)
    )

    print(results)

#running the main asynchronous function
asyncio.run(main())