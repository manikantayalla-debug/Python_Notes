#imported asyncio module
import asyncio

#created an asynchronous function task1
async def task1():
    #suspended coroutine for 3 sec before returning msg
    await asyncio.sleep(3)
    return "Task 1 Done"

#created an asynchronous function task1
async def task2():
    #suspended coroutine for 1 sec before returning msg
    await asyncio.sleep(1)
    return "Task 2 Done"

#created an asynchronous function task1
async def task3():
    #suspended coroutine for 3 sec before returning msg
    await asyncio.sleep(2)
    return "Task 3 Done"

#created an asynchronous function to call all 3 task coroutines concurrently
async def main():

    #Storing returned values in result and waiting till all 3 values are returned
    result = await asyncio.gather(
        task1(),
        task2(),
        task3()
    )

    print(result)

#running the main asynchronous function
asyncio.run(main())


#Observe the order of results in the list. Does it depend on which task completes first?
"""
 No
"""
