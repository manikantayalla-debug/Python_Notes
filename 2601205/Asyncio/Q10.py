#imported asycio module
import asyncio

#created an asynchronous function
async def square(n):
    #suspended coroutine for 2 sec before returning square of n
    await asyncio.sleep(2)
    return n*n

#created an asynchronous function to call all 3 square coroutines concurrently
async def main():
    #Storing returned values in result and waiting till all 3 values are returned
    result = await asyncio.gather(
        square(2),
        square(3),
        square(4)
    )

    print(result)
    
#running the main asynchronous function
asyncio.run(main())