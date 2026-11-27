#imported asyncio module
import asyncio

#created an asynchronous function
async def oddOrEven(n):
    #suspended coroutine for 1 sec before returning n is even or odd
    await asyncio.sleep(1)
    if n % 2 == 0 :
        return f"{n} is Even"

    return f"{n} is Odd"


n = int(input("Enter a no: "))

#running the asynchronous funtion oddOrEven and printing returned value
print(asyncio.run(oddOrEven(n)))