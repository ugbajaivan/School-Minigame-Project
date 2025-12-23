""" ENGINEER 1P13. Computing 3 Exercise 1 Solution. E

Solution, McMaster, 2024

Write a print_signature function that returns nothing but outputs the following 
to the shell, nicely formatted: 
    
    your name,  
    your student number and program,  
    COMPSCI 1MD3: Introduction to Programming, 
    Your professor’s name, and  
    the current term (e.g. Spring 2024) 
    
Save this function somewhere. You’ll be using it in your assignments from now on. 
"""

def print_signature():
    """ Outputs formatted student information header"""
    name = "Your name"
    num = "123456789"
    program = "Your program"
    course = "ENGINEER 1P13: Introduction to Programming"
    prof = "Ivan Ugbaja"
    term = "Fall 2024"

    print(name,num,program,course,prof,term,sep="\n")

print_signature()