#imported asyncio module
import asyncio

#created an asynchronous function
async def square(x):
    #suspended coroutine for 2 sec before returning square of x
    await asyncio.sleep(2)
    return x*x

#Accepting a number from user
n = int(input("Enter a no: "))

#running the asynchronous function square and printing returned value
print(asyncio.run(square(n)))