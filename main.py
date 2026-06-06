def calculate_bmi(weight, height):

    bmi = weight / (height ** 2)

    return round(bmi, 2)


def category(bmi):

    if bmi < 18.5:
        return "Underweight"

    elif bmi < 25:
        return "Normal Weight"

    elif bmi < 30:
        return "Overweight"

    else:
        return "Obese"


print("\nBMI CALCULATOR\n")

try:

    weight = float(input("Enter weight (kg): "))

    height = float(input("Enter height (meters): "))

    if weight <= 0 or height <= 0:
        print("Enter valid values")

    else:

        bmi = calculate_bmi(weight, height)

        result = category(bmi)

        print("\nYour BMI:", bmi)

        print("Category:", result)

except:

    print("Invalid input")