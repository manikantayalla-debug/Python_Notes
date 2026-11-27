#imported asyncio module
import asyncio

#created an asynchronous function
async def cube(x):
    #suspended coroutine for 2 sec before returning cube of x
    await asyncio.sleep(2)
    return x**3


#created an asynchronous function to call all 3 cube coroutines concurrently
async def main():

    #Storing return results in result and waiting till all 3 return values
    result = await asyncio.gather(
        cube(2),
        cube(3),
        cube(4)
    )

    print(result)

#running the main asynchronous function
asyncio.run(main())