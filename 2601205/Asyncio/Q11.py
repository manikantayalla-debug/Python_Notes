#imported asyncio module
import asyncio

#created an asynchronous function cube
async def cube(n):
    return n**3

#created an asynchronous function to call all 3 cube coroutines concurrently
async def main():
    #Storing returned values in result and waiting till all 3 values are returned
    result = await asyncio.gather(
        cube(2),
        cube(3),
        cube(5)
    )

    print(result)

#running the main asynchronous function
asyncio.run(main())