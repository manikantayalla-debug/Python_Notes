#imported asyncio module
import asyncio

#created an asynchronous function greet
async def greet(name):
    #suspended coroutine for 2 sec before returning welcome msg
    await asyncio.sleep(2)
    return f"Welcome, {name}!"

#created an asynchronous function to call all 3 greet coroutines concurrently
async def main():

    #Storing returned values in result and waiting till all 3 values are returned
    result = await asyncio.gather(
        greet("Manikanta"),
        greet("Soham"),
        greet("Saurav"),
    )

    print(result)

#running the main asynchronous function
asyncio.run(main())

