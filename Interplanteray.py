#Author:Leylani Reyes-Rivera
#DATE: OCT 1, 2025
#Purpose: Calculate Inter Planetary Weights
#formula: Weight = Earth_weight * Surface_gravity_factor
fMERCURY = '0.38'
fVENUS = '0.91'
fMOON = '0.165'
fMARS = '0.38'
fJUPITER = '2.34'
fSATURN = '0.93'
fURANUS = '0.92'
fNEPTUNE = '1.12'
fPLUTO = '0.066'
#name and weight prompts 
Name = input("Enter Your Name: ")
Earth_Weight = float(input("Enter Your Earth Weight :"))
print(f"{Name} Here are your weights on our Solar System's planets:")
#weight on Mercury 
Mercury_weight = Earth_Weight * 0.38
print(f"Weight on Mercury: { Mercury_weight: 10.2f}")
#weight on Venus
Venus_weight = Earth_Weight * 0.91
print(f"Weight on Venus: {Venus_weight: 10.2f}")
#weight on the moon
Moon_weight = Earth_Weight * 0.165
print(f"Weight on the Moon: {Moon_weight: 10.2f}")
#weight on mars
Mars_weight = Earth_Weight * 0.38
print(f"Weight on Mars: {Mars_weight: 10.2f}")
#weight on Jupiter
Jupiter_weight = Earth_Weight * 2.34
print(f"Weight on Jupiter: {Jupiter_weight: 10.2f}")
#weight on Saturn
Saturn_weight = Earth_Weight * 0.93
print(f"Weight on Saturn: {Saturn_weight: 10.2f}")
#Weight on Uranus
Uranus_weight = Earth_Weight * 0.92
print(f"Weight on Uranus: {Uranus_weight: 10.2f}")
#Weight on Neptune
Neptune_weight = Earth_Weight * 1.12
print(f"Weight on Neptune: {Neptune_weight: 10.2f}")
#Weight on Pluto
Pluto_weight = Earth_Weight * 0.066
print(f"Weight on Pluto: {Pluto_weight: 10.2f}")





