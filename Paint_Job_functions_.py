#Author: Leylani Reyes-Rivera
#Date:11/23/2025
#Purpose: Paint Job with functions and output files

#-----------------------------------------------------------------------------------

#1.)--------------------------------------------------------------------------------
import math
def fGetFloatInput(sPrompt):
    while True:
        try:
            fValue = float(input(sPrompt))
            if fValue > 0:
              

                return fValue
            else:
                print("Error: Value must be greater than zero.")
        except ValueError:
            print("Error: Please enter a valid number.")

print("--------------------------------------------------------")
            
#------------------------------------------------------------------------------------

#2.)Code getFLoat functions----------------------------------------------------------

fWall = fGetFloatInput("What is the square feet of the wall?:")

fPaint = fGetFloatInput("What is the paint price per gallon?:")

fGallon_Paint = fGetFloatInput("Enter feet per gallon:")

fLabor = fGetFloatInput("How many labor hours per gallon?:")

fLaborCost = fGetFloatInput("Cost of labor per hour?:")

print("--------------------------------------------------------")

#----------------------------------------------------------------------------------

#3.)prompt for state --------------------------------------------------------------


sState= input("What state is the job in?:")

print("--------------------------------------------------------")


#----------------------------------------------------------------------------------

#4.)Prompt for customers last name-------------------------------------------------


sCustomerLastName = input("Enter the costumer's last name: ")

print("--------------------------------------------------------")


#--------------------------------------------------------------------------------

#5.).Calculate how many gallons needed----------------------------------------------

def iGetGallonsOfPaint(fWall, fSqFtPerGallon):
    return math.ceil(fWall/ fSqFtPerGallon)


#----------------------------------------------------------------------------------

#5.) Cont. Total Labor hours-------------------------------------------------------
def fGetLaborHours(fLabor, iGallons):
    return fLabor * iGallons


#----------------------------------------------------------------------------------

#5.) Cont. Calculate Labor Cost-----------------------------------------------------
def fGetLaborCost(fLaborHours, fLaborCost):
    return fLaborHours * fLaborCost


#----------------------------------------------------------------------------------

#5.)Cont. Get paint Cost ----------------------------------------------------------
def fGetPaintCost(iGallons, fPaint):
    return iGallons * fPaint




#----------------------------------------------------------------------------------

#5.)Cont. Sales tax----------------------------------------------------------------
def fGetSalesTax(sState):
    sState = sState.upper()
    if sState == "CT": return 0.06
    if sState == "MA": return 0.0625
    if sState == "ME": return 0.085
    if sState == "NH": return 0.0
    if sState == "RI": return 0.07
    if sState == "VT": return 0.06
    return 0.0



#----------------------------------------------------------------------------------

#5.)Cont. Show cost Estimate-------------------------------------------------------
def vShowCostEstimate(fPaintCost, fLaborCost, fTaxRate, sCustomerLastName, iGallons, fLaborHours):
    fSubtotal = fLaborCost + fPaintCost
    fTaxAmount = fSubtotal * fTaxRate
    fTotal = fSubtotal + fTaxAmount

    sOutput = (
        f"Gallons Needed: {iGallons}\n"
        f"Total Labor Hours: {fLaborHours:.2f}\n"
        f"Paint Cost: ${fPaintCost:.2f}\n"
        f"Labor Cost: ${fLaborCost:.2f}\n"
        f"Tax Amount: ${fTaxAmount:.2f}\n"
        f"Total Cost: ${fTotal:.2f}\n"
    )

    # Print to screen
    print(sOutput)

    # Save to file
    sFilename = f"{sCustomerLastName}_PaintJobOutput.txt"
    with open(sFilename, "w") as file:
        file.write(sOutput)

#-----------------------------------------------------------------------------------
# 6.) Perform calculations
iGallons = iGetGallonsOfPaint(fWall, fGallon_Paint)
fLaborHours = fGetLaborHours(fLabor, iGallons)
fPaintCost = fGetPaintCost(iGallons, fPaint)
fLaborCost = fGetLaborCost(fLaborHours, fLaborCost)
fTaxRate = fGetSalesTax(sState)

#-----------------------------------------------------------------------------------
# 7.) Show estimate and save to file
vShowCostEstimate(fPaintCost, fLaborCost, fTaxRate, sCustomerLastName, iGallons, fLaborHours)


print("--------------------------------------------------------")
