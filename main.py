import math
def main():
    print("Welcome to the calculator! Please select your mode:")
    print("1. Regular calculator")
    print("2. Quadratic equation solver")
    print("Your calculations will be saved to a file named calc.log!")
    try:
        inpt = int(input("Select a mode: "))
        while inpt not in [1,2]:
            print("That's not a valid option!")
            inpt = int(input("Select a mode: "))
        if inpt == 1:
            reg_calculator()
        elif inpt == 2: 
            quadratic_calculator()
    except ValueError:
        print("That's not a valid option!")


def reg_calculator():
    print("Welcome to the regular calculator!")
    locals = {}
    try: 
        first_operand_raw = input("Please enter in your first operand! It can be a py statement: ")
        exec(f"first_operand = {first_operand_raw}",None,locals)
        first_operand = locals['first_operand']
        while type(first_operand) != int and type(first_operand) != float:
            print("Please enter in a statement that evaluates to a decimal or integer!")
            first_operand_raw = input("Please enter in your first operand! It can be a py statement: ")
            exec(f"first_operand = {first_operand_raw}",None,locals)
            first_operand = locals['first_operand']
            print(first_operand)

        op = input("Please enter your operand (one of +,-,*,/): ")
        while op not in ["+","-","*","/"]:
            print("Invalid operand!")
            op = input("Please enter your operand (one of +,-,*,/): ")

        # clear locals dict to prevent assignment issues...?
        # locals = {}
        second_operand_raw = input("Please enter in your second operand! It can be a py statement: ")
        exec(f"second_operand = {second_operand_raw}",None,locals)
        second_operand = locals["second_operand"]
        while type(second_operand) != int and type(second_operand) != float:
            print("Please enter in a statement that evaluates to a decimal or integer!")
            second_operand_raw = input("Please enter in your second operand! It can be a py statement: ")
            exec(f"second_operand = {second_operand_raw}",None,locals)
            second_operand = locals["second_operand"]

        statement = f"{first_operand}{op}{second_operand}"

        exec(f"result={statement}", None, locals)
        result = locals['result']
        print(f"Result: {first_operand_raw} {op} {second_operand_raw} = {first_operand} {op} {second_operand} = {result}")
        save_calc(f"{first_operand_raw} {op} {second_operand_raw} evaluated into {first_operand} {op} {second_operand} = {result}")
        print("Thank you for using this calculator! Exiting...")
    except Exception as e:
        # error can probably occur during input
        print(f"An error occured during execution! Restarting...")
        print(e)
        main()

def quadratic_calculator():
    print("Welcome to the quadratic calculator!")
    print("This calculator calculates the (real) solutions to equations of the form ax^2 + bx + c!")
    try:
        a = int(input("Input the value for a (should be an integer, decimals will be truncated): "))
    except ValueError:
        # error can probably occur during input
        print(f"Invalid input format!")
        quadratic_calculator()
    try:
        b = int(input("Input the value for b: "))
    except ValueError:
        # error can probably occur during input
        print(f"Invalid input format!")
        quadratic_calculator()

    try:
        c = int(input("Input the value for c: "))
    except ValueError:
        # error can probably occur during input
        print(f"Invalid input format!")
        quadratic_calculator()
    
    det = b**2 - (4 * a * c)
    if det < 0:
        # no solution
        print(f"There isn't a real solution for {a}x^2 + {b}x + {c}!")
        save_calc("No solution found for {a}x^2 + {b}x + {c}!")
    elif det == 0:
        # there is one solution
        solve = (-b + math.sqrt(det)) / (2 * a)
        print(f"The one solution for {a}x^2 + {b}x + {c} is x = {solve}")
        save_calc(f"One solution found for {a}x^2 + {b}x + {c}: x = {solve}")
    else:
        # solve 
        x1 = (-b - math.sqrt(det)) / (2 * a)
        x2 = (-b + math.sqrt(det)) / (2 * a)
        print(f"The solutions for {a}x^2 + {b}x + {c} are x = {x1} and x = {x2}")
        save_calc(f"Two solutions found for {a}x^2 + {b}x + {c}: x = {x1} and x = {x2}")

def save_calc(calc_string):
    with open(f"calc.log", "a+") as file:
        file.write(calc_string + "\n")


if __name__ == "__main__":
    main()