#writing risky code inside try block and raising ValueError if marks are invalid
try:
    marks = float(input("Enter your marks: "))
    if marks < 0 or marks >100:
        raise ValueError("Marks cannot be below 0 or above 100")
#catching ValueError and priting appropriate msg
except ValueError as e:
    print(f"Error: {e}")
#If there are not issues in try block, priting users marks.
else:
    print(f"Your marks : {marks}")
