def main():
    x = int(input("What's x?"))
    y = int(input("What's y?"))
    b = input("What's the operation? (+, -, *, /) ")
    match b:
        case "+":
            print(f"{x} + {y} = {x + y}")
        case "-":
            print(f"{x} - {y} = {x - y}")
        case "*":
            print(f"{x} * {y} = {x * y}")
        case "/":
            if y == 0 or x == 0:
                print("Can't divide by zero!")
            else:
                print(f"{x} / {y} = {x / y}")
        case _:
            print("Invalid operation!")

main()





