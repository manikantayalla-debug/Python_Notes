try:
    #accepting users age
    age = int(input("Enter your age: "))
    #checking if age < 18 to raise ValueError
    if age < 18:
        raise ValueError("Not Eligible for driving license")
#Catching ValueError and printing msg
except ValueError as e:
    print(f"Error: {e}")
#else block to print an appropriate msg when everythings good
else:
    print("Eligible for driving license")