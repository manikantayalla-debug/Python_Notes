# Study the following program and write down the expected output. Then execute the program and verify your answer.

# ```python
# import asyncio

# async def task1():
#     print("Task 1 Started")
#     await asyncio.sleep(2)
#     print("Task 1 Completed")

# async def task2():
#     print("Task 2 Started")
#     await asyncio.sleep(1)
#     print("Task 2 Completed")

# async def main():
#     await asyncio.gather(task1(), task2())

# asyncio.run(main())
# ```


# Answer the following:

# 1. Which statements are printed first?
"""Task 1 Started
   Task 2 Started
           """

# 2. Which task completes first?
"""
Task 2 Completed first
"""

# 3. Why doesn't Task 1 block Task 2 while waiting?
"""
Because its an asynchronous function, other corutines are executed during wait time.
"""


# 4. Approximately how long does the program take to finish?
"""
2 seconds
"""