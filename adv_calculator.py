import math

def calculator():
    print("Advanced Calculator")
    print("You can type full expressions like: 3+5*2-4/2")
    print("Or use commands: sqrt 16, pow 2 5, square 7, mod 10 3")
    print("Type 'exit' to quit.\n")

    while True:
        expr = input(">>> ")

        if expr.lower() == "exit":
            print("Goodbye!")
            break

        try:
            tokens = expr.split()

            # Handle special commands
            if tokens[0].lower() == "sqrt":
                print(math.sqrt(float(tokens[1])))

            elif tokens[0].lower() == "pow":
                print(math.pow(float(tokens[1]), float(tokens[2])))

            elif tokens[0].lower() == "square":
                print(float(tokens[1]) ** 2)

            elif tokens[0].lower() == "mod":
                print(float(tokens[1]) % float(tokens[2]))

            else:
                # Default: evaluate normal math expression
                result = eval(expr, {"_builtins": None}, math.dict_)
                print(result)

        except Exception as e:
            print("Error:", e)


if _name_ == "_main_":
    calculator()