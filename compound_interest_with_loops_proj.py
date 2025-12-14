
#Author: Leylani Reyes-Rivera
#Date: 11/5/25
#Purpose: Compound Interest with Loops

#------------------------------------------
#1.Prompt user for deposit & validate input
#-----------------------------------------



while True:

    try:
        fDeposit = float(input("What is the present value or your original deposit (positive value): "))
        if fDeposit <= 0 :
            print(f"Deposit must be a positive number!")
            continue

    except ValueError:
        print(f" Input must be a positive numeric value  > 0!" )
        continue
    else:
        break

#----------------------------------------------
#2. prompt user for interest rate and validate



while True:
    try:
        fRate_percent= float(input("What is the Interest Rate (positive value): "))
        if fRate_percent <=0:
            print(f"Interest rate must be a positive number!")
            
    except ValueError:
        print(f" Input must be a positive numeric value  > 0!" )

    else:
        break
    
#-----------------------------------------------

#3. Prompt user for number of months and validate



while True:
    try:
        iMonths = int(input(f" How many times per year is the interest compounded?: "))
        if iMonths <= 0 :
            print(f"Must be a positive number!")
            
    except ValueError:
        print(f" Input must be a positive numeric value  > 0!" )
    else:
        break

    
#-------------------------------------------------

        
#4. prompt user for goal and validate



while True:
    try:
        fGoal = float(input(f" what is the goal amount?: "))
        if fGoal < 0:
            print("Amount must be a positive number with a value greater than 0!")

    except ValueError:
        print(f" Input must be a positive numeric value  > 0!" )
    else:
        break

#-------------------------------------------------


#5. Covert annual rate to monthly


fMonthly_Rate=(fRate_percent/100)/12
print(f"\nYour monthly interest rate is: {fMonthly_Rate:.4f}")



#--------------------------------------------------

print("\n---Monthly Balance Output---")


#---------------------------------------------------
    

#6. Calculate and output the month number and current balance

fBalance = fDeposit

for m in range(1, iMonths +1):
    fInterest = fBalance * fMonthly_Rate
    fBalance += fInterest
    print(f"After month{m} balance = ${fBalance:,.2f}")


#---------------------------------------------------

print("\n---Goal Prediction---")

#-------------------------------------------------    



#7. Calculate how many months to reach the goal


if fGoal ==0 :
    print("Goal is $0. It takes 0 months to reach the goal.")

else:
    fBalance_Goal =fDeposit
    iMonths_to_Goal = 0

while fBalance_Goal < fGoal:
    iMonths_to_Goal += 1
    fInterest = fBalance_Goal * fMonthly_Rate
    fBalance_Goal += fInterest

print(f"It will take {iMonths_to_Goal:,} months to reach your goal of ${fGoal:,.2f}.")


    


    
    
            











