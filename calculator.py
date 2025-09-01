
# value = input('Enter values:' )

def calculate():
   
    input_values = input(' Enter two numbers and an operator, e.g 4, 5, +: ' ).split(',')
  
    if len(input_values) != 3 :
        input_values = input(' Enter all three values - two numbers and an operator, e.g 4, 5, + :' ).split(',')
   
    
    first_value = float(input_values[0].strip())
    second_value = float(input_values[1].strip())
    operator = input_values[2].strip()

    # if first_value == '' or  second_value == '' or operator == '':

    
    print(first_value)
    print(second_value)
    print(operator)
    

    if operator == '+' or operator.lower() == 'add':
        return first_value + second_value
    elif operator == 'x' or operator.lower() == 'multiply':
        return first_value * second_value
    elif operator == '/' or operator.lower() == 'division':
        if second_value == 0:
            return 'Zero Error, cannot divide by 0'
        return first_value / second_value
    elif operator == '-' or operator.lower() == 'subtract':
        return first_value - second_value
    else :
        input_values = input(' The third value must be a valid operator, enter any of +, /, - or x after the two numbers, e.g 3, 5, /: ' ).split(',')  
        return input_values
   
        
    

    

calculation_result = calculate()

print(calculation_result)
    
    