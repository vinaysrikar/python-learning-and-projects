def celsius_to_fahrenheit(celsius):
    return (celsius*9/5)+32
    
def fahrenheit_to_celsius(fahrenheit):
    return (fahrenheit-32)*5/9

def kilometers_to_miles(kilometers):
    return kilometers*0.621371

def miles_to_kilometers(miles):
    return miles*1.60934


  
print("----- UNIT CONVERTER -----")
print("1. Celsius to Fahrenheit")
print("2. Fahrenheit to Celsius")
print("3. Kilometers to Miles")
print("4. Miles to Kilometers")

choice = int(input("enter the choice:"))  
if choice == 1:
  celsius = float(input("Enter the celsius temperature:"))
  print("Fahrenheit:", celsius_to_fahrenheit(celsius))
elif choice == 2:
  fahrenheit = float(input("Enter the fahrenheit temperature:"))
  print("Celsius:", fahrenheit_to_celsius(fahrenheit))
elif choice == 3:
  kilometers = float(input("enter the kilometers:"))
  print("Miles:", kilometers_to_miles(kilometers))
elif choice == 4:
  miles = float(input("enter the miles:")) 
  print("Kilometers:", miles_to_kilometers(miles))
else:
  print("Invalid Choice")
