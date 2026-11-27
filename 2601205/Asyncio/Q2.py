#imported asyncio module
import asyncio

#Created an asynchronous function
async def counter():
    #loop to count 1 to 5 with 1 sec delay in between
    for i in range(1,6):
        #suspended coroutine for 1 sec in each iteration
        #sleeping first before priting to avoid delay after printing 5
        await asyncio.sleep(1)
        print(i)

#running the asynchronous function
asyncio.run(counter())