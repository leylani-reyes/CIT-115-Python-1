#Author:Leylani Reyes-Rivera
#Date:12/12/25
#Purpose: Real Estate Analyzer

#prompt user for a property sales value and then return a float------------------------------------


def getFloatInput(s_prompt):
    while True:
        s_user_input = input(s_prompt + " ")
        try:
            f_value = float(s_user_input)
            if f_value <= 0:
                print("Number greater than 0")
                continue

            return f_value

        except ValueError:
            print("Input number greater than 0")
#compute median of a sorted list & determine how many items are in the list--------------------
            
def getMedian(l_sorted_values):
    i_count = len(l_sorted_values)
    if i_count == 0:
        raise ValueError("Median is undefined for empty list")
    #Integer midpoint
    i_mid = i_count // 2

    if i_count % 2 == 1:
        return float(l_sorted_values[i_mid])
    
    f_left_middle = l_sorted_values[i_mid - 1]
    f_right_middle = l_sorted_values[i_mid]
    f_median = (f_left_middle + f_right_middle) / 2.0
    return f_median

def get_yes_no(s_prompt):
    while True:
        s_answer = input(s_prompt + " ").strip()

        if s_answer in ("Y", "y"):
            return True
        elif s_answer in ("N", "n"):
            return False



def main():
    print("REAL ESTATE ANALYZER")
    print("----------------------------------------")

#create a list & input loop for all entries----------------------------------------------------
    l_sales = []
    while True:
        f_sales_price = getFloatInput("Enter property value")

        l_sales.append(f_sales_price)

        b_another = get_yes_no("Enter a value Y or N")
        if not b_another:
            break
#sort from smallest ----------------------------------------------------------------------------
    l_sales.sort()


    
#print a header---------------------------------------------------------------------------------
    print(f"\n With {len(l_sales)} entries:")

    for i_index, f_value in enumerate(l_sales, start=1):
        print(f"Property {i_index} ${f_value:,.2f}")

#min values-------------------------------------------------------------------------------------
    f_min = min(l_sales)
    
#maximum values---------------------------------------------------------------------------------
    f_max = max(l_sales)

#sum of values----------------------------------------------------------------------------------
    f_total = sum(l_sales)

#average----------------------------------------------------------------------------------------
    f_average = f_total / len(l_sales)

#median sales------------------------------------------------------------------------------------
    f_median = getMedian(l_sales)

#commission total---------------------------------------------------------------------------------
    f_commission = f_total * 0.03

#output-------------------------------------------------------------------------------------------
    print(f"Minimum: ${f_min:,.2f}")
    print(f"Maximum: ${f_max:,.2f}")
    print(f"Total: ${f_total:,.2f}")
    print(f"Average: ${f_average:,.2f}")
    print(f"Median: ${f_median:,.2f}")
    print(f"Commission: ${f_commission:,.2f}")

if __name__== "__main__":
    main()
print("-------------------------------------")
