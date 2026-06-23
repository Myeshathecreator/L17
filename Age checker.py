def check_age():
    try:
        age=int(input("Enter your age: "))
        if age %2==0:
            print(f"The age {age} is even")
        else:
            print(f"The age {age} is odd.")
    except ValueError as ex:
        print("The error is", ex)
check_age()        



