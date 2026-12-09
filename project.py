"""
COMP 1110 Fall 2026 Group Project
Group Members: Jacob Feser, Tadiwanashe Dondo, Munashe Isaac Chapoka
Everyday Useful Calculator
"""

from rich import print
import requests

# Global Variables Checked / called by the Log Function
longest_line = 0
log_text = []


def main():
    """ Function # 1: The Main Function
    The Main method doubles as the Menu Function
    Author: Jacob Feser
    """
    inputcode = "1"
    while True:
        print("COMP 1110 Project Fall 2026\nJacob Feser, Tadiwanashe Dondo, Munashe Isaac Chapoka")
        print("Select an Option (Type the Option Number to use that function):\n 1. [underline]L[/underline]oan Interest Calculator\n 2. [underline]U[/underline]nit Converter\n 3. u[underline]S[/underline]eful Car Details Calculator\n 4. [underline]C[/underline]urrency Converter\n 5. [underline]P[/underline]aint Area Calculator\n 6. [underline]D[/underline]iscount Calcuator\n 7. [underline]E[/underline]lectricity Cost Calcuator\n 0. e[underline]X[/underline]it")
        inputcode = input("Code: ").upper()
        match inputcode:
            case 'X':
                print("Exiting Program, Thank you for using [bold]The Everyday Calculator[/bold]")
                Log(1,"Menu",(inputcode+", Exit"))
                break
            case '0':
                print("Exiting Program, Thank you for using [bold]The Everyday Calculator[/bold]")
                Log(1,"Menu",(inputcode+", Exit"))
                break
            case 'L':
                print("Loan Interest Calculator Selected")
                Log(1,"Menu",(inputcode+", LIC"))
                LoanInterest()
            case '1':
                print("Loan Interest Calculator Selected")
                Log(1,"Menu",(inputcode+", LIC"))
                LoanInterest()
            case 'U':
                print("Unit Converter Selected")
                Log(1,"Menu",(inputcode+", UC"))
                UnitConverter()
            case '2':
                print("Unit Converter Selected")
                Log(1,"Menu",(inputcode+", UC"))
                UnitConverter()
            case 'S':
                print("Useful Car Details Calculator Selected")
                Log(1,"Menu",(inputcode+", CDC"))
                CarDetails()
            case '3':
                print("Useful Car Details Calculator Selected")
                Log(1,"Menu",(inputcode+", CDC"))
                CarDetails()
            case 'C':
                print("Currency Converter Selected")
                Log(1,"Menu",(inputcode+", CC"))
                CurrencyConverter()
            case '4':
                print("Currency Converter Selected")
                Log(1,"Menu",(inputcode+", CC"))
                CurrencyConverter()
            case 'P':
                print("Paint Area Calculator Selected")
                Log(1,"Menu",(inputcode+", PAC"))
                Paint()
            case '5':
                print("Paint Area Calculator Selected")
                Log(1,"Menu",(inputcode+", PAC"))
                Paint()
            case 'D':
                print("Discount Calculator Selected")
                Log(1,"Menu",(inputcode+", DC"))
                Discount()
            case '6':
                print("Discount Calculator Selected")
                Log(1,"Menu",(inputcode+", DC"))
                Discount()
            case 'E':
                print("Electricity Cost Calculator Selected")
                Log(1,"Menu",(inputcode+", ECC"))
                ElectricityCost()
            case '7':
                print("Electricity Cost Calculator Selected")
                Log(1,"Menu",(inputcode+", ECC"))
                ElectricityCost()
            


def LoanInterest():
    """Function # 2: The Loan Interest Calculator
    Author: Tadiwanashe Dondo
    """
    print(1)
    # LOAN INTEREST CALCULATOR
    # Created by: Tadiwanashe Dondo


    def loan_calculator():

        print("\n===== LOAN INTEREST CALCULATOR =====")

        # Ask the user for loan details
        loan_amount = float(input("Enter loan amount ($): "))
        interest_rate = float(input("Enter annual interest rate (%): "))
        monthly_payment = float(input("Enter monthly payment ($): "))

        # Check if inputs are valid
        if loan_amount <= 0 or interest_rate < 0 or monthly_payment <= 0:
            print("Invalid input. Please enter valid values.")
            return

        # Convert annual interest rate to monthly rate
        monthly_rate = interest_rate / 100 / 12

        balance = loan_amount
        total_interest = 0
        months = 0

        # Check if payment is enough
        if monthly_payment <= loan_amount * monthly_rate:
            print("Monthly payment is too small to repay the loan.")
            return

        # Calculate loan repayments
        print("\n===== REPAYMENT DETAILS =====")

        while balance > 0.01:

            interest = balance * monthly_rate
            total_interest += interest

            payment = min(monthly_payment, balance + interest)

            balance = balance + interest - payment
            months += 1

            print(f"Month {months}: Remaining balance = ${balance:.2f}")

        # Calculate total repayment
        total_paid = loan_amount + total_interest

        years = months // 12
        remaining_months = months % 12

        # Display final results
        print("\n===== LOAN SUMMARY =====")
        print(f"Original Loan: ${loan_amount:.2f}")
        print(f"Interest Rate: {interest_rate:.2f}%")
        print(f"Monthly Payment: ${monthly_payment:.2f}")
        print(f"Total Interest: ${total_interest:.2f}")
        print(f"Total Repayment: ${total_paid:.2f}")
        print(f"Time to Repay: {years} years and {remaining_months} months")
        loan_repay_func_output = f"Original Loan: ${loan_amount:.2f}, Interest Rate: {interest_rate:.2f}, Monthly Payment: ${monthly_payment:.2f}, Total Interest: ${total_interest:.2f}, Total Repayment: ${total_paid:.2f}, Time to repay: {years} and {remaining_months} months"
        Log(2, "Loan Calc - Loan", loan_repay_func_output)


    def investment_calculator():

        print("\n===== INVESTMENT CALCULATOR =====")

        # Ask for investment details
        amount = float(input("Enter investment amount ($): "))
        rate = float(input("Enter annual interest rate (%): "))
        time = float(input("Enter investment period (years): "))

        if amount <= 0 or rate < 0 or time < 0:
            print("Invalid input. Please enter valid values.")
            return

        # Calculate compound interest
        final_amount = amount * (1 + rate / 100) ** time

        interest_earned = final_amount - amount

        print("\n===== INVESTMENT SUMMARY =====")
        print(f"Initial Investment: ${amount:.2f}")
        print(f"Interest Earned: ${interest_earned:.2f}")
        print(f"Final Amount: ${final_amount:.2f}")
        loan_repay_func_output = f"Initial Investment: ${amount:.2f}, Interest Earned: ${interest_earned:.2f}, Final Amount: ${final_amount:.2f}"
        Log(2, "Loan Calc - Investment", loan_repay_func_output)


    # Main menu
    while True:

        print("\n===== FINANCIAL CALCULATOR =====")
        print("1. Loan Interest Calculator")
        print("2. Investment Calculator")
        print("3. Exit")

        choice = input("Choose an option: ")

        if choice == "1":
            loan_calculator()

        elif choice == "2":
            investment_calculator()

        elif choice == "3":
            print("Thank you for using the calculator!")
            break

        else:
            print("Invalid choice. Try again.")

        print(1)


def UnitConverter():
    """Function # 3: The Unit Converter
    Author: Tadiwanashe Dondo
    """
    def unit_converter():

        print("\n== UNIT CONVERTER ==")
        print("1. Km → M")
        print("2. M → Km")
        print("3. M → Ft")
        print("4. Ft → M")
        print("5. M → Cm")
        print("6. Cm → M")
        print("7. M → mm")
        print("8. mm → M")

        choice = input("\nChoose conversion: ")

        if choice == "1":
            km = float(input("Enter km: "))
            print("M :", km * 1000)
            Log(3,"Unit Converter - 1",(f"{km} km = {km*1000} m"))

        elif choice == "2":
            m = float(input("Enter meters: "))
            print("K :", m / 1000)
            Log(3,"Unit Converter - 2",(f"{m} m = {m/1000} km"))

        elif choice == "3":
            m = float(input("Enter meters: "))
            print("Ft:", m * 3.28084)
            Log(3,"Unit Converter - 3",(f"{m} m = {m*3.28084} ft"))

        elif choice == "4":
            ft = float(input("Enter feet: "))
            print("M:", ft * 0.304823)
            Log(3,"Unit Converter - 4",(f"{ft} ft = {ft * 0.304823} m"))

        elif choice == "5":
            m = float(input("Enter meters: "))
            print("Cm:", m * 100)
            Log(3,"Unit Converter - 5",(f"{m} m = {m*100} cm"))

        elif choice == "6":
            cm = float(input("Enter centimeters: "))
            print("M:", cm / 100)
            Log(3,"Unit Converter - 6",(f"{cm} cm = {cm/100} m"))

        elif choice == "7":
            m = float(input("Enter meters: "))
            print("mm:", m * 1000)
            Log(3,"Unit Converter - 7",(f"{m} m = {m*1000} mm"))

        elif choice == "8":
            mm = float(input("Enter millimeters: "))
            print("M:", mm / 1000)
            Log(3,"Unit Converter - 8",(f"{mm} mm = {mm/1000} m"))

        else:
            print("try again my broo!")

    while True:
        unit_converter()
        again = input("\nConvert again? (yes/no): ")

        if again.lower() != "yes":
            print("Thank you visca barcelona visca catalunya !")
            break

def CarDetails():
    """Function # 4: The Useful Car Details Calculator
    Author: Munashe
    """
    print("\n///// Useful car Details Calculator /////\n")
    

    # Enter information 
    Destination =input("Enter destination")
    Distance = float(input("Enter the distance:"))
    liters = float(input("Enter liters of fuel:"))
    fuel_price = float(input("Enter the fuel price per liter:$"))

    # Calculate costs and efficiency 
    kilometers_per_liter = Distance/ liters 
    miles_per_galon = kilometers_per_liter* 2.3521
    fuel_cost = liters* fuel_price 

    print("\n---Fuel Efficiency & Cost--")
    print(f"Journey to:{Destination}")
    print(f"Distance travelled:{Distance:.2f}km")
    print(f"Fuel used:{liters:.2f}liters")
    print(f"Fuel efficiency:{kilometers_per_liter:.2f}kml")
    print(f"Fuel efficiency in mpg:{miles_per_galon:.2f}mpg")
    print(f"Total fuel cost:${fuel_cost}")

    car_func_output = f"Journey to: {Destination}, Travelled: {Distance:.2f}km, Fuel used: {liters:.2f}l, Fuel eff: {kilometers_per_liter:.2f}kml or {miles_per_galon:.2f}mpg, Total cost: ${fuel_cost:.2f}"
    Log(4,"Car Details",car_func_output)

    #Prevent from automatically rolling over to the next cycle of the menu.
    input("Press any button to continue...")
    
def CurrencyConverter():
    """Function # 5: The Currency Converter
    Author: Jacob Feser
    """
    def checkcurrency(isocode):
        isocode = isocode.strip().upper()
        # print(isocode)
        codelist = []
        for i in range (1,len(codessplitup)):
            workingdic = (codessplitup[i])
            codelist.append(workingdic["code"].strip().upper())
            # print(codelist)
        for j in range (0,len(codelist),1):
            # print(f"{isocode} and {codelist[j]}")
            if isocode == codelist[j]:
                # print("Valid Code, continue.")
                return(True)
            # print(f"checked {j} codes")
        return(False)

    def getcurrencysymbol(isocode):
        isocode = isocode.strip().upper()
        for i in range (1,len(codessplitup)):
            workingdic = (codessplitup[i])
            if isocode == workingdic["code"]:
                return(workingdic["symbol"])

    def userentered(choice):
        if (choice == 1):
            inputone = input("Origin Currency (ISO Code): ").strip().lower()
            if (inputone == "help"):
                for i in range (1,len(codessplitup)):
                    workingdic = (codessplitup[i])
                    print(f"ISO code for {workingdic["name"]} is {workingdic["code"]}\nAsset Type: {workingdic["type"]}\n")
                print(f"To see this list again, type \"help\" again. Or, enter a source Currency Code.")
                Log(5,"Curr Conv","HELP")
                return(None,None)
            elif (inputone == "x"):
                return(inputone,None)
            else:
                if (checkcurrency(inputone) == False):
                    print("Please enter a valid ISO Code. \nIf you require a list of ISO codes, type \"help\"")
                    return(None,None)
                else:
                    inputonesymbol = getcurrencysymbol(inputone)
                    return(inputone,inputonesymbol)
        if (choice == 2):
            inputtwo = input("Target Currency (ISO Code): ").strip().lower()
            if (checkcurrency(inputtwo) == False):
                print("Please enter a valid ISO Code. \nIf you require a list of ISO codes, type \"help\"")
                return(None,None)
            else:
                inputtwosymbol = getcurrencysymbol(inputtwo)
                return(inputtwo,inputtwosymbol)
        if (choice == 3):
            inputthree = -1
            while float(inputthree) < 0:
                inputthree = input("Input amount of Origin Currency to be converted: ")
                if float(inputthree) < 0:
                    print("Invalid Input, please enter a non-negative amount.")
            return(inputthree)

    # Retrieve current list of currencies, create a list / dictionary of all available currencies

    currencylist = requests.get("https://api.frankfurter.dev/v2/currencies")

    currencylist = currencylist.text

    length = len(currencylist)
    listofbreaks = [0]
    codessplitup = {str:str}

    for i in range(1,length,1):
        if (currencylist[i-1] == "}" and currencylist[i] == "," and currencylist[i+1] == "{"):
            listofbreaks.append(i)
    listofbreaks.append(len(currencylist))

    splitbycurrency = []

    for k in range (0,len(listofbreaks)-1):
        splitbycurrency.append(currencylist[listofbreaks[k]:listofbreaks[k+1]])

    for i in range(0,len(splitbycurrency)):
        # Set the open line as a working handle (? I think that is what its called?)
        line = splitbycurrency[i]

        # Make sure all variable are reset
        codesubstring = ""
        namesubstring = ""
        currencycodelocation = 0
        currencycodelocationend = len(line)
        currencynamelocation = 0
        currencynamelocationend = len(line)

        # Find and extract the Currency Code (3 or 4 letters)
        currencycodelocation = line.find("code") + 7
        codesubstring = line[currencycodelocation:]
        currencycodelocationend = codesubstring.find(",") -1
        codesubstring = codesubstring[:currencycodelocationend]

        # Find and extract the Currency Name (various length)
        namesubstring = line[currencycodelocationend+currencycodelocation:]
        currencynamelocation = namesubstring.find("name") + 7
        namesubstring = namesubstring[currencynamelocation:]
        currencynamelocationend = namesubstring.find("\"")
        namesubstring = namesubstring[:currencynamelocationend]

        # Find and extract the Currency Symbol (various length)
        currencysymbollocation = line.find("symbol") + 9
        symbolsubstring = line[currencysymbollocation:]
        currencysymbollocationend = symbolsubstring.find(",") -1
        symbolsubstring = symbolsubstring[:currencysymbollocationend]

        # Find and extrac the type of Currency (various length)
        currencytypelocation = line.find("type") +7
        typesubstring = line[currencytypelocation:]
        currencytypelocationend = typesubstring.find(",") -1
        typesubstring = typesubstring[:currencytypelocationend].capitalize()

        # Assign the generated strings to a dictionary, which will in turn be assigned to a dictionary of fixed codes.
        details = {"code": codesubstring, "name": namesubstring, "symbol": symbolsubstring, "type": typesubstring}

        # Assign the Code & name to a dictionary
        codessplitup[i+1] = details

    # Repeating Menu
    while (True):
        print(f"Welcome to the Currency Calculator!\nFor a List of Available Currencies & Their ISO Codes, type \"HELP\"\nTo exit this calculator, type \"x\"")
        # Gather Inputs
        currin = None
        while currin == None:
            currin,insym = userentered(1)
        if currin == "x":
            break
        else:
            currin = str(currin)
        currout,outsym = userentered(2)
        originamount = float(userentered(3))
    
        response = requests.get(f"https://api.frankfurter.dev/v2/rate/{currin}/{currout}")
        rawresponse = response.text

        # Extract the Rate from the returned string
        rateis = rawresponse.find("rate") +6
        rateend = rateis + rawresponse[rateis:].find("}")
        correctrate = float(rawresponse[rateis:(rateend)])

        # CONVERT & PRINT
        targetamount = float(originamount * correctrate)
        currency_converter_output = f"{insym} {originamount:.2f} ({currin.upper()}) = {outsym} {targetamount:.2f} ({currout.upper()})"
        Log(5,"Curr Conv",currency_converter_output)
        print(currency_converter_output)

        #Prevent from automatically rolling over to the next cycle of the menu.
        input("Press any button to continue...")

    # Exit Function, return to main menu
    return(0)

def Paint():
    """Function # 6: The Paint (Area) Calculator
    Author: Munashe
    """
    print("\n/////Paint Area Calculator/////\n")
    print("1. Calculate area of a single surface")
    print("2. Calculate area of all walls")

    choice = int(input("Enter your choice:"))
    
    if choice == 1:
        height = float(input("Enter height:"))
        width = float(input("Enter width:"))
        cost_per_metresquare = float(input("Enter cost of paint per metre square:"))
        area = height * width
        Total_cost = area * cost_per_metresquare
        print(f"paintable surface area:{area:.2f}m**2")
        print(f"Total_cost:${Total_cost:.2f}")
        paint_func_output = f"paintable surface area: {area:.2f}m**2, Total cost: ${Total_cost:.2f}"
        Log(6,"Paint Area Calc - Single Wall",paint_func_output)
        
    elif choice ==2:
        height = float(input("Enter heigth:"))
        width = float(input("Enter width:"))
        length = float(input("Enter Length:"))
        cost_per_metresquare = float(input("Enter cost of paint per metre square:"))
        area = (2 * length * height) + (2 * width * height)
        cutout_length = float(input("Enter cutout length:"))
        cutout_width = float(input("Enter cutout width:"))
        window_area = cutout_length * cutout_width
        paintable_area = area - window_area
        cost = cost_per_metresquare * paintable_area
        print(f"Total area of room:{area:.2f}m**2")
        print(f"Total paintable area:{paintable_area:.2f}m**2")
        print(f"Total cost of paint the room:${cost:.2f}")
        paint_func_output = f"Total area of room: {area:.2f}m**2, Total paintable area: {paintable_area:.2f}m**2, Total cost of paint the room: ${cost:.2f}"
        Log(6,"Paint Area Calc - Full Room",paint_func_output)
    
    else:
        print("Invalid choice try again")   

    #Prevent from automatically rolling over to the next cycle of the menu.
    input("Press any button to continue...")

def Discount():
    """Function # 7: The Discount Calculator
    Author: Munashe
    """
    print("\n/////Discount Calculator/////\n")
    print("1. Calculate price with a 1 discount")
    print("2. Calculate price with layered discounts")

    choice = int(input("Enter your choice:"))

    if choice == 1:
        original_price = float(input("Enter original price:"))
        discount_percent = float(input("Enter discount percent:"))
        discount_amount = original_price * (discount_percent / 100)
        final_price = original_price - discount_amount
        print(f"Original price:${original_price:.2f}")
        print(f"Discount amount:${discount_amount:.2f}")
        print(f"Discounted price:${final_price:.2f}")
        discount_func_output = f"Original price: ${original_price:.2f}, Discount amount: ${discount_amount:.2f}, Discounted price: ${final_price:.2f}"
        Log(7,"Discount Calc - Single Discount",discount_func_output)

    elif choice == 2:
        original_price = float(input("Enter original price:"))
        layers = int(input("Enter number of discounts:"))
        final_price = original_price

        for i in range(1, layers + 1):
            discount_percent = float(input(f"Enter discount percent for discount {i}:"))
            discount_amount = final_price * (discount_percent / 100)
            final_price = final_price - discount_amount
            print(f"Price after discount {i}:${final_price:.2f}")

        total_savings = original_price - final_price
        print(f"Original price:${original_price:.2f}")
        print(f"Total savings:${total_savings:.2f}")
        print(f"Final price after all discounts:${final_price:.2f}")
        discount_func_output = f"Original price: ${original_price:.2f}, Total savings: ${total_savings:.2f}, Final price after all discounts: ${final_price:.2f}"
        Log(7,"Discount Calc - Layered Discounts",discount_func_output)

    else:
        print("Invalid choice try again")

    #Prevent from automatically rolling over to the next cycle of the menu.
    input("Press any button to continue...")


def ElectricityCost():
    """Function # 8: The Electricity Cost Calculator
    Author: Tadiwanashe Dondo
    """
    def electricity_calculator():

        print("\n= ELECTRICITY COST =")

        usage = float(input("Enter electricity usage (kWh): "))
        days = int(input("Enter number of days: "))

        print("\nTWO-TIER RATE")
        low = float(input("Put low rate: "))
        high = float(input("Put high rate: "))
        limit = float(input("Put usage limit: "))
        base1 = float(input("Put daily base charge: "))

        print("\nFLAT RATE")
        flat = float(input("Access flat rate: "))
        base2 = float(input("Access daily base charge: "))

        if usage < 0 or days <= 0 or low < 0 or high < 0 or flat < 0 or limit < 0 or base1 < 0 or base2 < 0:
            print("wrong input!")
            return

        # Calculate two-tier cost
        if usage <= limit:
            cost1 = usage * low
        else:
            cost1 = (limit * low) + ((usage - limit) * high)

        cost1 = cost1 + (base1 * days)

        # Calculate flat rate cost
        cost2 = (usage * flat) + (base2 * days)

        print("\n===== RESULTS =====")
        print("Two-tier cost: $", round(cost1, 2))
        print("Flat rate cost: $", round(cost2, 2))

        if cost1 < cost2:
            print("Two-tier rate is cheaper.")
            print("You save: $", round(cost2 - cost1, 2))
            Log(8,"Hydro Bill Calc", (f"Two-tier cost: ${round(cost1,2)}, Flat rate cost: ${round(cost2,2)}, Two-tier recommended, to save ${round(cost2-cost1,2)}"))

        elif cost2 < cost1:
            print("Flat rate is cheaper.")
            print("You save: $", round(cost1 - cost2, 2))
            Log(8,"Hydro Bill Calc", (f"Two-tier cost: ${round(cost1,2)}, Flat rate cost: ${round(cost2,2)}, Flat rate recommended, to save ${round(cost1-cost2,2)}"))

        else:
            print("Both rates cost the same.")

    electricity_calculator()

    #Prevent from automatically rolling over to the next cycle of the menu.
    input("Press any button to continue...")

def Log(fxnnum, fxnname, calldetails):
    """Function # 9: The Data Log Function
    Author: Jacob Feser
    """
    global longest_line
    call_num = len(log_text)

    # Normalise Variables
    call_num_str = str(call_num)
    fxnnum = str(fxnnum)
    fxnname = str(fxnname)
    calldetails = str(calldetails)

    # Add Log Entry to end of list.
    new_line = "Call "+call_num_str+": Function #"+fxnnum+" - \""+fxnname+"\": "+calldetails
    log_text.append(new_line)

    if int(len(new_line)) > longest_line:
        longest_line = len(new_line)
    
    
def PrintLog():
    # Print Log output after program exited
    print("\n[bold]Usage Log Printout:[/bold]")

    ## Print as many "-" dashes as the longest line, so the break is always the same length as the longest line
    x=0
    while x < longest_line:
        print("-", end = '')
        x = x+1
    print()
    for line in log_text:
        print(line)
    
if __name__ == "__main__":
    main()
    # Prevent User from missing the goodbye message, especially in case the Log output is very long.
    input("Press any button to see Usage Log...")
    PrintLog()