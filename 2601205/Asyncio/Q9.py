#imported asyncio module
import asyncio

#created an asynchronous function
async def greet():
    #suspended coroutine for 2 sec before printing welcome
    await asyncio.sleep(2)
    print("Welcome!")

async def goodbye():
    #suspended coroutine for 2 sec before printing welcome
    await asyncio.sleep(2)
    print("Goodbye!")

#created an asynchronous function to call 2 add coroutines concurrently
async def main():
    await asyncio.gather(
        greet(),
        goodbye()
    )

#running the main asynchronous function
asyncio.run(main())


