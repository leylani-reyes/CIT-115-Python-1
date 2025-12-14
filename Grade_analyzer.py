#Author: Leylani Reyes- Rivera
#Date: 10/22/25
#Purpose: Grade Analyzer

#header
print('--------------------------------------------------------------')
print('GRADE ANALYZER')
print('--------------------------------------------------------------')

#Named constants
MAX_TEST = 4


#initializing an accumulator variable
total=0.0

#1. Prompt for Name 
strName = input(f"Name of person that we are calculating the grade for: ")
print('--------------------------------------------------------------')




#2. Prompt for test scores
fltScores= []

for i in range(1, MAX_TEST +1):
        score= float(input(f"Test {i}: "))

#4. Make sure test is not less than 0.
if score < 0:
        print("Test scores have to be more than 0.")
        exit()
fltScores.append(score)

#3. prompt user to drop lowest grade
strLowest_grade = input("Would you like to drop the lowest grade?(Y or N): ")


#5.Drop lowest grade
if strLowest_grade.upper() not in ['Y', 'N']:
    print('Enter Y or N to drop the lowest grade.')
    exit()


#6 & 7. whether to drop grade
if strLowest_grade.upper() == 'Y':
    lowest = fltScores[0]
    for s in fltScores:
        if s < lowest:
            lowest = s

            fltScores.remove(lowest)
            print(f"Lowest score {lowest} dropped.")
            fltAverage = float(sum(fltScores)) / len(fltScores)
            print('This is the average with the lowest grade dropped:{fltAverage:.2f} ')
        else:
                fltAverage = float(sum(fltScores)) / len(fltScores)
                print(f"This is the average without droppigng the lowest grade: {fltAverage:.2f}")


#8. Letter Grade

if fltAverage >= 97.0:
    strLetter = "A+"
elif fltAverage >= 94.0:
    strLetter= "A"
elif fltAverage >= 90.0:
    strLetter= "A-"
elif fltAverage >=87.0:
    strLetter = "B+"
elif fltAverage >= 84.0:
    strLetter = "B"
elif fltAverage >= 80.0:
    strLetter = "B-"
elif fltAverage >= 77.0:
    strLetter= "C+"
elif fltAverage >= 74.0:
    strLetter = "C"
elif fltAverage >= 70.0:
    strLetter = "C-"
elif fltAverage >= 67.0:
    strLetter = "D+"
elif fltAverage >= 64.0:
    strLetter = "D-"
elif fltAverage >= 60.0:
    strLetter = "F"



#12-14 output results


print(f'Name: {strName}')
print(f'Average: {fltAverage:.1f}')
print(f'Letter Grade: {strLetter}')
print('--------------------------------------------------------------')















    
    
    












    

