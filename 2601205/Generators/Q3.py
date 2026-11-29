#Created an generator function
def numbers():
    yield 10
    yield 20
    yield 30
    yield 40
    yield 50

#created an generator object
number = numbers()
#printing values returned by generator function using next
print(next(number))
print(next(number))
print(next(number))
print(next(number))
print(next(number))