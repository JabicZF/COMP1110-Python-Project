# COMP 1110 - Everyday Calculator

#### Team: Tadiwanashe Dondo, Munashe Isaac Chapoka, Jacob Feser — COMP 1110, Fall 2026
#### Repository: <https://github.com/JabicZF/COMP1110-Python-Project>

## Description
### The Problem
Many Everyday Problems are difficult to solve without a calculator, and many people don’t actually know the math required to do some conversions, or calculations, and rather choose to Google an answer, which takes more time, and more energy than a dedicated calculator would.

### The Solution
A dedicated Calculator, with many options for different Everyday Uses, will allow users to solve their problems and questions simply and easily. An Easy-to-understand UI will also lower the barrier-to-entry

### I/Os
The Inputs for this program will all be user-generated, as users will type their selections and queries. The output will be two-fold. First, the user will see a printed response, and then, when they choose to quit the program, a Log will be generated, with a list of all inputs, outputs, and calculations performed throughout the session. 


## The files
### project.py
project.py contains 9 functions:
1. Menu (Main) - (Jacob)
This Function will let you choose which calculator function you want to use. It will accept inputs as numbers, single letters, or whole words to get to the right function. From this main() function, all other functions will be able to be called
2. Loan Interest Calculator - (Tadiwanashe Dondo)
This Function will take in a Loan Period, the Interest Rate, and the Base Payment, and will output how long it will take you to pay it back. Additionally, the math can be used in reverse to calculate how much interest you will gain on an investment over time.
3. Unit Converter - (Tadiwanashe Dondo)
This Function will take in a value and a unit type (e.g. 4 Kilometers), and let the user choose which unit they want to convert to (e.g. Feet), and then perform the conversion.
4. Useful Car Details Calculator-(Muanshe)
This Function will offer several options: First, given a distance and fuel used, it will calculate the Fuel Efficiency. Alternatively, given a fuel quantity and Fuel Efficiency, it will return to the user a distance that they can travel. Finally, given a distance and Fuel efficiency, it will calculate the Fuel required for that trip.
5. Currency Converter - (Jacob)
Given an amount (in a source currency), and a destination currency, This function will convert the given amount into the Destination Currency. This function might have to be scaled back or eliminated, because it might be too difficult to source current currency conversion rates.
6. Paint  (Area) Calculator - (Munashe)
This Function will take in dimensions (e.g. 4’ x 8’), and the number of coats of paint that will be applied, and return the area of paint required to cover that area. It can also take the dimensions of a room (e.g. 4’ x 8’ x 8’), as well as the area of things that won’t be painted (e.g. Window 2’ x 4’), and coats planned, and calculate the paint required for all 4 walls (assuming the user isn’t painting the cut-out sections).
7. Discount Calculator-(Munashe) 
This Function will take in a base price for an item, as well as a discount percent, and return the discounted price. Additionally, if you have more layers of discounts (i.e. the item has a discount of 25% off, and you have a coupon that gives you 30% off your final price), the Function will let you calculate the final price with layered discounts.
8. Electricity Cost - Tadiwanashe Dondo 
This Function will take in three different electricity rates, a two-tiered rate for low and high electricity usage, as well as a flat rate, and the point where the first rate switches to the second rate (in kWh). It will also take in a base (daily) rate for each rate style, and a usage period. Then, given a certain usage, it will calculate the price using the two-tiered rate, and the flat rate, and tell you which is a better deal.
9. Data Log - (Jacob)
This Function will record all inputs and outputs used in a session, and save them to a text file, so that the results can be more easily stored, used, and tested.

### test_project.py — what each test checks.
We are using a non-standard Test Function, that verifies that all our code compiles, and that standard inputs function properly.

### requirements.txt — which libraries, and why you need them.
rich - Used to make menu text fancy
requests - Used for Currency Converter to request API data
builtins - Used to simulate inputs in test_project.py 

### data/ — what is in it and where it came from.
Currency Conversion Data is called from [https://api.frankfurter.dev/v2/]
- Currency List comes from [https://api.frankfurter.dev/v2/currencies]
- Currency Rates comes from [https://api.frankfurter.dev/v2/rate/tzs/kes] (TZS and KES are just example currencies)

## Design decisions
### Jacob Feser:
In the Main Function, which is actually the Menu, I chose to use a switch-case system to choose an input, for several reasons. First, it was because I was learning about Switch-Cases in another Programming Class at that time (COMP 1130). Secondly, it meant that after calling a function, the user would return to the Menu. I also chose to use the **rich** package specifically while writing this function, because I wanted to be able to underline the Letters that could also be typed to enter a function (i.e. to exit you can type "**0**" or "**X**"). This is a very cool looking addition and I am glad I did it.

The second main design decision I made was to set up ALL functions (except Log, which I will explain) as Void Functions. This was so that All Functions could be self-contained, with their own menu designs, their own inputs, outputs, etc. With no danger of crashing other parts of the program. For me, this was because I was worried that the Currency Converter Function could potentially break disastrously, as I had never used an API Call before, and I was not sure how that work in python. I also thought this might protect against strangely implemented code in ANYONE's section as well, meaning that we would limit our risk as a team of destroying the entire project on accident.

Within the Currency Converter, I chose to use the website I did (api.frankfurter.dev/v2/......) because I found it was a Key-less API, which meant that it was simpler to set up the converter. Then, I chose to do things in several sequential steps rather than in long, complicated single lines of code because I wanted to make sure I could understand what each thing did. It took me several attempts to get the indexes (indices?) right, and produce results like "**Tanzanian Shilling**" rather than offset garbage like " **me":"Tanzanian Shi** ", which was frustrating, but once I got it working, it felt very nice.

The Log Function was originally going to be much more complicated, as I wanted to write all the logged outputs to a File, alongside when they were called (UTC timestamp), so that if you checked **Calculator_Log.txt** you could see the outputs of EVERY TIME the file was run, and the total number of times the file was run. However, I didn't get around to coding that function until last-minute, and settled on simply doing an in-session log & log print-out, which seemed like it still held the vibe of the same idea.

I used no AI for my coding, because I feel like it doesn't help me learn anything unless I do the coding myself. I often looked up answers to specific problems I was having, or references. 

### Munashe:
The functions i did are the cardetail calculator, paint area and discount calculator these are helpful for day to day living and can make life easier.
For my functions they were just basic calculator so i used mostly strings and f string and math opperations. For the paint calculator i used if and elif so the user can chose between 2 options first area for a single and area for a full room.
The discount calculator was the most complex function of mine this on i used the for loop that summed the layers of discounts if there is more than one discount.

### Tadiwanashe Dondo:
### Reasons for Choosing My Three Functions

I chose to develop the Loan Interest Calculator, Unit Converter and Electricity Cost Calculator because I wanted to create useful programs that solve everyday problems and make calculations easier, faster and more accurate for users. I chose the Loan Interest Calculator because many people take loans without fully understanding how interest affects the amount they eventually have to repay. This function helps users calculate interest, estimate their repayment period and understand how their monthly payments affect their loan balance. I chose the Unit Converter because people often work with different measurement units in school, business, construction and everyday activities. I wanted to create a simple program that allows users to convert measurements such as kilometers, meters, feet, centimeters and millimeters without having to calculate everything manually. Lastly, I chose the Electricity Cost Calculator because electricity is an important everyday expense, and people need to understand how much they are spending on energy. This function allows users to compare flat and two-tier electricity rates, calculate their estimated costs and identify which pricing plan would save them more money. Overall, I wanted my three functions to be practical, easy to use and relevant to real life situations while also improving my Python programming skills.




## How to run it
pip install -r requirements.txt
python3 project.py

## How to run the tests
pytest test_project.py

## Known limitations
### Jacob Feser 
Several Functions do not validate inputs, they may crash the program. 

If the API Response format changes, the Currency Converter may break.

Log Function cannot be saved externally by user unless they do it manually.

### Munashe

### Tadiwanashe Dondo
The calculators only support the specific units, interest calculations and electricity pricing options that have been programmed, meaning they cannot handle every possible situation.

The programs depend on users entering correct information. Incorrect or unexpected inputs may cause errors or produce inaccurate results.

## Individual contributions
Jacob Feser - Main() (Menu Function), CurrencyConverter(), and Log(fxnnum, fxnname, calldetails) (including Log Calls in other functions and the PrintLog() Function)

Tadiwanashe Dondo - LoanInterest(),UnitConverter(),ElectricityCost()

Munashe - CarDetails(), Paint(), Discount()

## Sources
Any external code, tutorial, or documentation you drew on, and where it is used.
### Jacob Feser
[https://www.w3schools.com/python] - General Python Explanations & Documentation 
[https://rich.readthedocs.io/en/stable/index.html] - How to use the RICH package
[https://pypi.org/project/requests/] - How to use the REQUESTS package
[https://api.frankfurter.dev/v2/] - Live Currency Data
[https://docs.python.org/3/library/builtins.html] - How to use the BUILTINS package
[https://stackexchange.com/] - Solutions to spefcific Python Questions
### Munashe

### Tadiwanashe Dondo
