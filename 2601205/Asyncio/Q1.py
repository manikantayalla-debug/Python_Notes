#imported asyncio module
import asyncio

#Created an asynchronous function
async def greet():
    print("Hello")
    #Suspended the greet coroutine  for 2 secs
    await asyncio.sleep(2)
    print("Welcome to Python")


#running the asynchronous funtion
asyncio.run(greet())