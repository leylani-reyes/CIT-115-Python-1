#Author: Leylani Reyes-Rivera
#Date: 11/5/25
#Purpose Compound Interest Code with loops 
#formula: FV=PV(1+r/m)**mt


#Variables
#PV=present value
#R= interest rate or stated rate
#FV= future value
#m= Number of times compounding occurs
#t= number of periods


#1.prompt user for deposit and interest rate
PV= float(input( f"Enter present value or principal amount to be invested: $"))
while RV != num:
    print("Enter a valid number)
    
R=float(input(f"Enter annual nominal interest rate or 'stated' rate: "))

#Calculate interest rate

r = R / 100

print(f"Your interest rate is: {r:.2f}%")

#Input prompts continued

m= int(input(f" How many times per year is the interest compounded?: "))



t= float(input(f" How many years will the account ear interest?: "))




#Future Value Calculations

FV = PV*(1+r/m)**(m*t)

print(f"The future value of your investement is: ${FV:.2f}")
