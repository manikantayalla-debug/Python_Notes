#imported asyncio module
import asyncio

#created an asynchronous function
async def countdown():

    #loop to count 5 to 1 with 1 sec delay in between
    for i in range(5,0,-1):
        print(i)
        #suspended coroutine for 1 sec in each iteration
        await asyncio.sleep(1)

    print("Time's Up!")

#running the asynchronous function
asyncio.run(countdown())