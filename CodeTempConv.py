#Author:Leylani Reyes Rivera
#Date: 10/19/2025
#Purpose: Code Temperature Converter

#Welcome message
print(f' Welcome to Leylani\'s Code Temperature Converter')




#Input Prompts
fTemp= float(input("Enter a Temperature:"))
sTemp_type= input(f"Is the temp F for Fahrenheit or C for Celsius?").lower()
#Validate Input
if  sTemp_type not in ('f', 'c'):
    print("Enter an F or C only.")
else:
#Farenheit to Celsius
        if sTemp_type == 'f':
            if fTemp > 212:
                print("Temp can't be greater than 212")
            else:
                    fCelsius= (5.0/9.0) *(fTemp - 32)
                    print(f"The Celsius equivalent is: {fCelsius:.1f} dergrees celsius")
#Celsius to farenheit
        if sTemp_type == 'c':
            if fTemp > 100:
                print("temp can't be greater than 100")
            else:
                    fFahrenheit = (9.0/5.0) *(fTemp + 32)
                    print(f"The Fahrenheit equivelant is: {fFahrenheit:.1f} degrees fahrenheit")
     
        


