#imported asyncio module
import asyncio

#created an asynchronous function
async def greet(name):
    #suspended coroutine for 2 sec before greeting
    await asyncio.sleep(2)
    print(f"Welcome, {name}!")

#created an asynchronous function to call all 3 greet coroutines concurrently
async def main():
    await asyncio.gather(
    greet("Manikanta"),
    greet("Yash"),
    greet("Pratik")
    )

#running the main asynchronous function
asyncio.run(main())