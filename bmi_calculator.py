
# BMI CALCULATOR
# Python Programming Internship Project

def get_positive_number(message):

    while True:
        try:
            value = float(input(message))

            if value <= 0:
                print("Error: Please enter a positive value.")
            else:
                return value

        except ValueError:
            print("Error: Please enter a valid numeric value.")


def calculate_bmi(weight, height):

    bmi = weight / (height ** 2)
    return bmi


def get_bmi_category(bmi):

    if bmi < 18.5:
        return "Underweight"

    elif bmi < 25:
        return "Normal"

    elif bmi < 30:
        return "Overweight"

    else:
        return "Obese"


def main():

    print("=" * 40)
    print("         BMI CALCULATOR")
    print("=" * 40)

    # Get user input
    weight = get_positive_number(
        "Enter your weight in kg: "
    )

    height = get_positive_number(
        "Enter your height in meters: "
    )

    # Calculate BMI
    bmi = calculate_bmi(weight, height)

    # Find category
    category = get_bmi_category(bmi)

    # Display result
    print("\n" + "=" * 40)
    print("           BMI RESULT")
    print("=" * 40)

    print(f"Your BMI is: {bmi:.2f}")
    print(f"Category: {category}")

    print("=" * 40)
    print("Thank you for using BMI Calculator!")


# Start the program
if __name__ == "__main__":
    main()
