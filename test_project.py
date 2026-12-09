"""
COMP 1110 Fall 2026 Group Project
Group Members: Jacob Feser, Tadiwanashe Dondo, Munashe Isaac Chapoka
Everyday Useful Calculator

Test File
"""


"""
An Explanation: All of our functions (Except Log) were set up as Void functions, even though this was not reccomended. 
This was necessary, because sandboxing was required otherwise team members would break code.
However, The Assert function doesn't work otherwise, so instead I (Jacob) spent a LONG time finding out how to simulate inputs, so we could test anyways
the "answers" variable holds a list of inputs into each function, to verify that it works. 
Doing this I did actually find a few bugs, namely a spot in the Currency Converter that returned only one value, when the function was supposed to return 2 values.
"""

from rich import print
import requests
import builtins
import project

# Global Test Inputs
answers = iter(["x","1","100000","6","1500","3","1","1","yes","2","1","yes","3","1","yes","4","1","yes","5","1","yes","6","1","yes","7","1","yes","8","1","no","Vancouver","380","15","1.469"," ","help","tzs","kes","1000"," ","usd","cad","1"," ","x","1","20","40","5"," ","2","20","40","60","5","5","5"," ","1","100","15"," ","2","100","2","15","15"," ","1000","15","0.08","0.1","1500","0.02","0.09","0.02"," "])

ispassed = False
LogOutput = []

def test_input(prompt=""):
    value = next(answers)
    return(value)

builtins.input = test_input

def func1test():
    funnum = 1
    print("Testing Function 1")
    project.main()
    #project.PrintLog()
    ispassed = True
    print("Test Passed")
    return(ispassed)

def func2test():
    funnum = 2
    print("Testing Function 2")
    project.LoanInterest()
    #project.PrintLog()
    ispassed = True
    print("Test Passed")
    return(ispassed)

def func3test():
    funnum = 3
    print("Testing Function 3")
    project.UnitConverter()
    ispassed = True
    print("Test Passed")
    return(ispassed)

def func4test():
    funnum = 4
    print("Testing Function 4")
    project.CarDetails()
    ispassed = True
    print("Test Passed")
    return(ispassed)

def func5test():
    funnum = 5
    print("Testing Function 5")
    project.CurrencyConverter()
    ispassed = True
    print("Test Passed")
    return(ispassed)

def func6test():
    funnum = 6
    print("Testing Function 6")
    project.Paint()
    project.Paint()
    ispassed = True
    print("Test Passed")
    return(ispassed)

def func7test():
    funnum = 7
    print("Testing Function 7")
    project.Discount()
    project.Discount()
    ispassed = True
    print("Test Passed")
    return(ispassed)

def func8test():
    funnum = 8
    print("Testing Function 8")
    project.ElectricityCost()
    ispassed = True
    print("Test Passed")
    return(ispassed)

def func9test():
    print("Testing Function 9")
    project.Log(8,"Log","Testing Function")
    ispassed = True
    print("Test Passed")
    return(ispassed)


print("Do not enter inputs while functions are being checked")
Passed = (func1test() and func2test() and func3test() and func4test() and func5test() and func6test() and func7test() and func8test() and func9test())
if (Passed == True):
    project.PrintLog()
    print("\n[bold][bright_green]*** All Tests Passed, All Inputs function.*** [/bright_green][/bold]")
else:
    print("FAILURE in Tests. Not ready to submit...")
