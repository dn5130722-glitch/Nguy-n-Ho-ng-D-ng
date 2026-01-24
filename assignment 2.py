#1
def check_zander_length():
    limit = 42
    length = float(input("Enter the length of the zander in centimeters: "))
    
    if length < limit:
        difference = limit - length
        print(f"Release the fish back into the lake.")
        print(f"The fish is {difference:.1f} cm below the size limit.")
    else:
        print("The fish meets the size limit. You can keep it!")




#2
def describe_cabin_class():
    cabin = input("Enter the cabin class (LUX, A, B, C): ").upper()
    
    if cabin == "LUX":
        print("LUX: upper-deck cabin with a balcony.")
    elif cabin == "A":
        print("A: above the car deck, equipped with a window.")
    elif cabin == "B":
        print("B: windowless cabin above the car deck.")
    elif cabin == "C":
        print("C: windowless cabin below the car deck.")
    else:
        print("Invalid cabin class.")





#3
def check_hemoglobin():
    sex = input("Enter biological sex (male/female): ").lower()
    value = float(input("Enter hemoglobin value (g/l): "))
    
    if sex == "female":
        if value < 117:
            print("Hemoglobin value is low.")
        elif 117 <= value <= 155:
            print("Hemoglobin value is normal.")
        else:
            print("Hemoglobin value is high.")
    elif sex == "male":
        if value < 134:
            print("Hemoglobin value is low.")
        elif 134 <= value <= 167:
            print("Hemoglobin value is normal.")
        else:
            print("Hemoglobin value is high.")
    else:
        print("Invalid input for sex.")




#4
def is_leap_year():
    year = int(input("Enter a year: "))
    
    if (year % 4 == 0 and year % 100 != 0) or (year % 400 == 0):
        print(f"{year} is a leap year.")
    else:
        print(f"{year} is not a leap year.")







#5
import math

def calculate_unit_price(diameter, price):
    radius_m = (diameter / 2) / 100  # Convert cm to meters
    area = math.pi * (radius_m ** 2)
    unit_price = price / area
    return unit_price

def compare_pizzas():
    # Pizza 1
    d1 = float(input("Enter diameter of pizza 1 (cm): "))
    p1 = float(input("Enter price of pizza 1 (USD): "))
    
    # Pizza 2
    d2 = float(input("Enter diameter of pizza 2 (cm): "))
    p2 = float(input("Enter price of pizza 2 (USD): "))
    
    unit_price1 = calculate_unit_price(d1, p1)
    unit_price2 = calculate_unit_price(d2, p2)
    
    print(f"\nPizza 1 unit price: ${unit_price1:.2f}/m²")
    print(f"Pizza 2 unit price: ${unit_price2:.2f}/m²")
    
    if unit_price1 < unit_price2:
        print("Pizza 1 provides better value for money.")
    elif unit_price2 < unit_price1:
        print("Pizza 2 provides better value for money.")
    else:
        print("Both pizzas have the same unit price.")

# To run the comparison:
# compare_pizzas()