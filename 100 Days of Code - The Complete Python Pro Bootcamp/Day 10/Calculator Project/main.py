from art import *
def add(n1, n2):
    """This function adds two numbers"""
    return n1 + n2

def subtract(n1, n2):
    """This function subtracts two numbers"""
    return n1 - n2

def multiply(n1, n2):
    """This function multiplies two numbers"""
    return n1 * n2

def divide(n1, n2):
    """This function divides two numbers"""
    return n1 / n2

def exponent(n1, n2):
    """This function exponents two numbers"""
    return n1 ** n2

calculations = {
    "+": add,
    "-": subtract,
    "*": multiply,
    "/": divide,
    #"exponent": exponent
}

#input("What is the first number?")
go_on = "yes"
print(logo)
print("Welcome to the Calculator!")
n1 = float(input("Please enter the first number: "))
while go_on == "yes":
    for symbol in calculations:
        print(symbol)
    #n1 = float(input("Please enter the first number: "))
    operation = input("Please enter the operation '+', '-', '*' or '/': ")
    n2 = float(input("Please enter the second number: "))
    #if operation in calculations:
    answer = calculations[operation](n1, n2)
    print(f"{n1} {operation} {n2} = {answer}")
    #print(answer)
    accumulate = input("Do you want to continue calculating with your answer(yes/no): ")
    if accumulate == "yes":
        n1 = answer
    else:
        go = input("Do you wish to continue? (yes/no): ")
        if go == "yes":
            go_on = "yes"
            n1 = float(input("Please enter the first number: "))
        else:
            go_on = "no"

#Alternate method turn this into a function called calculator and call the function within itself, this is called recursion

