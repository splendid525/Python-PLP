calc = "yes"
while calc.lower()=="yes" :
    first_number = float(input("First number:"))
    second_number = float(input("Second number:"))
    operator = input("Operator:")
    if operator == "+":
        sum = first_number+second_number
        print("Sum =" + str(sum))
    elif operator == "-":
        difference = first_number-second_number
        print("difference =" + str(difference))
    elif operator == "*":
        product = first_number*second_number
        print("Product = " + str(product))
    elif operator == "/":
        quotient = first_number/second_number
        print("Quotient = " + str(quotient))
    else:
        print("Error: App can only perform addition, subtraction, multiplication and division")
    calc = input("Do you want to perform another calculation? ")