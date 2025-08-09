def check_positive():
    n = int(input("Enter your number : "))
    if n < 0:
        print("Number -ve")
        return
    print("Number +ve")
    check_positive()

check_positive()
