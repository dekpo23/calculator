import numpy as np
from scipy import stats
from typing import Union, Optional

# Simple Calculator Program

# Function to add two numbers
def add(a: Union[int, float], b: Union[int, float]) -> Union[int, float]:
    return a + b

# Function to subtract second number from first
def subtract(a: Union[int, float], b: Union[int, float]) -> Union[int, float]:
    return a - b

# Function to multiply two numbers
def multiply(a: Union[int, float], b: Union[int, float]) -> Union[int, float]:
    return a * b

# Function to divide first number by second
def divide(a: Union[int, float], b: Union[int, float]) -> Union[int, float]:
    if b != 0:
        return a / b
    else:
        return "Error: Division by zero"

# Function to raise one number to the power of another
def raise_to_pow(a: Union[int, float], b: Union[int, float]) -> Union[int, float]:
    return a ** b
    
# Function to obtain exponential of number
def exp(a: Union[int, float]) -> Union[int, float]:
    return np.exp(a) 

def square_root(a):
    return a ** 0.5

# Logarithms and Trigs
def log(base, number):
    return (np.log10(number) / np.log10(base))

def ln(number):   
    return np.log(number)

def sin_rad(angle):
    return np.round(np.sin(angle), 4)

def sin_deg(angle):
    return np.round(np.sin(np.deg2rad(angle)), 4)

def cos_rad(angle):
    return np.round(np.cos(angle), 4)

def cos_deg(angle):
    return np.round(np.cos(np.deg2rad(angle)), 4)

def tan_rad(angle):
    return np.round(np.tan(angle), 4)

def tan_deg(angle):
    return np.round(np.tan(np.deg2rad(angle)), 4)


# Function to obtain remainder
def mod(a, b):
    if b != 0:
        return a % b
    else:
        return "Error: Division by zero"


# Matrices
def matrix_mul(a, b):
    return np.round(np.dot(a, b), 2)


def matrix_add(a, b):
    return a + b

def invert_matrix(a):
    return np.linalg.inv(a)

def transpose_matrix(a):
    return a.T
    
def determinant(a):
    return np.linalg.det(a)

def eigen_value(a):
    return np.round(np.linalg.eig(a.T)[0], 4)   # <-- fixed 'arr' to 'a'


# Stats (Ungrouped Data)
def mean(a):
    return np.mean(a)

def median(a):
    return np.median(a)

def mode(a):
    return stats.mode(a, keepdims=True)[0][0]

def get_range(a):
    return max(a) - min(a)

def variance(a):
    return np.round(np.var(a), 2)

def standard_deviation(a):
    return np.round(np.std(a), 2)

def quantile(a, d):
    return np.quantile(a, d)


def inter_quantile_range(a):
    return np.quantile(a, 0.75) - np.quantile(a, 0.25)

def coef_var(a):
    cv = np.round((np.std(a) / np.mean(a)) * 100, 2)
    return f'{cv}%'

def detect_outliers(a):
    arr = np.array(a)
    q1 = np.quantile(a, 0.25)
    q3 = np.quantile(a, 0.75)
    iqr = q3 - q1
    return arr[(arr < q1 - (1.5 * iqr)) | (arr > q3 + (1.5 * iqr))] 


def define_matrix():
    rows = int(input("Enter no of rows: "))
    cols = int(input("Enter no of columns: "))   # <-- fixed: was 'columns'
    array = []
    
    for i in range(rows):
        values_list = []
        for j in range(cols):
            value = float(input(f"Enter value at row {i} and column {j}: "))
            values_list.append(value)
        array.append(values_list)
    return np.array(array)

def define_array():
    numbers = []
    while True:
        num = input('Enter number here, press enter to stop')
        if num == '':
            break
        elif num.isnumeric() == False:
            print('Invalid Input')
        else:
            numbers.append(float(num))
    return numbers
    
# Function for error handling, input validation and result display
def main():
    while True:
        try:
            # Display Main Menu
            print("Select Calculation Category")
            print("1. Basic Calculation")
            print("2. Logarithms and Trigs")
            print("3. Matrix operations")
            print("4. Statistics")
            print("5. Exit")
            
            choice_menu = int(input("Enter choice (1/2/3/4/5): "))

            if choice_menu == 1:
                while True:
                    print("Select operation:")
                    print("1. Add")
                    print("2. Subtract")
                    print("3. Multiply")
                    print("4. Divide")
                    print("5. Modulus")
                    print("6. Exponential")
                    print("7. Square Root")
                    print("8. Raise to Power")
                    print("9. Back")

                    choice = int(input("Enter choice: "))

                    if choice in range(1, 6):
                        num1 = float(input("Enter first number: "))
                        num2 = float(input("Enter second number: "))

                        if choice == 1:
                            print("Result:", add(num1, num2))
                        elif choice == 2:
                            print("Result:", subtract(num1, num2))
                        elif choice == 3:
                            print("Result:", multiply(num1, num2))
                        elif choice == 4:
                            print("Result:", divide(num1, num2))
                        elif choice == 5:
                            print("Result:", mod(num1, num2))

                    elif choice == 6:
                        num1 = float(input("Enter number: "))
                        print("Result:", exp(num1))

                    elif choice == 7:
                        num1 = float(input("Enter number: "))
                        print("Result:", square_root(num1))

                    elif choice == 8:
                        a = float(input("Enter base number: "))
                        b = float(input("Enter exponent: "))
                        print("Result:", raise_to_pow(a, b))

                    elif choice == 9:
                        break
                    else:
                        print("Invalid input")

            elif choice_menu == 2:
                while True:
                    print("Select Operations")
                    print("1. Logarithm (any base)")
                    print("2. Natural Log")
                    print("3. Trigonometric functions")
                    print("4. Back")
                    choice = int(input("Enter choice: "))

                    if choice == 1:
                        base = float(input("Enter base: "))
                        value = float(input("Enter value: "))
                        print("Result:", log(base, value))
                    elif choice == 2:
                        value = float(input("Enter value: "))
                        print("Result:", ln(value))
                    elif choice == 3:
                        while True:
                            print("1. Radians")
                            print("2. Degrees")
                            print("3. Back")
                            choice_ang = int(input("Select Preferred option: "))
                            if choice_ang == 1:
                                while True:
                                    print("1. sin")
                                    print("2. cos")
                                    print("3. tan")
                                    print("4. Back")
                                    choice_trig = int(input("Make Selection: "))
                                    if choice_trig == 1:
                                        print("Result:", sin_rad(float(input("Enter angle: "))))
                                    elif choice_trig == 2:
                                        print("Result:", cos_rad(float(input("Enter angle: "))))
                                    elif choice_trig == 3:
                                        print("Result:", tan_rad(float(input("Enter angle: "))))
                                    elif choice_trig == 4:
                                        break
                                    else:
                                        print("Invalid Input")
                            elif choice_ang == 2:
                                while True:
                                    print("1. sin")
                                    print("2. cos")
                                    print("3. tan")
                                    print("4. Back")
                                    choice_trig = int(input("Make Selection: "))
                                    if choice_trig == 1:
                                        print("Result:", sin_deg(float(input("Enter angle: "))))
                                    elif choice_trig == 2:
                                        print("Result:", cos_deg(float(input("Enter angle: "))))
                                    elif choice_trig == 3:
                                        print("Result:", tan_deg(float(input("Enter angle: "))))
                                    elif choice_trig == 4:
                                        break
                                    else:
                                        print("Invalid Input")
                            elif choice_ang == 3:
                                break
                            else:
                                print("Invalid Input")

                    elif choice == 4:
                        break
                    else:
                        print("Invalid Input")

            elif choice_menu == 3:
                while True:
                    print("Select operation:")
                    print("1. Matrix Multiplication")
                    print("2. Transpose Matrix")
                    print("3. Matrix Inverse")
                    print("4. Determinant")
                    print("5. EigenValues")
                    print("6. Back")

                    choice_matrix = int(input("Enter choice: "))

                    if choice_matrix == 1:
                        while True:
                            print('Select operation:')
                            print('1. Scalar multiplication')
                            print('2. Matrix multiplication')
                            print('3. Back')
                            choice_scalar = int(input('Enter choice:'))
                            if choice_scalar == 1:
                                scalar = float(input('Enter scalar: '))
                                matrix = define_matrix()
                                print(f"Result:\n{matrix_mul(scalar, matrix)}")
                            elif choice_scalar == 2:
                                matrix1 = define_matrix()
                                matrix2 = define_matrix()
                                if matrix1.shape[1] == matrix2.shape[0]:
                                    print(f"Result:\n{matrix_mul(matrix1, matrix2)}")
                                else:
                                    print("Multiplication not possible")
                            elif choice_scalar == 3:
                                break
                            else:
                                print('Invalid Input')

                    elif choice_matrix == 2:
                        matrix = define_matrix()
                        print(f"Result:\n{transpose_matrix(matrix)}")

                    elif choice_matrix == 3:
                        matrix = define_matrix()
                        if matrix.shape[0] == matrix.shape[1]:
                            print(f"Result:\n{invert_matrix(matrix)}")
                        else:
                            print("Matrix not Invertible")

                    elif choice_matrix == 4:
                        matrix = define_matrix()
                        if matrix.shape[0] == matrix.shape[1]:
                            print(f"Result:\n{determinant(matrix)}")
                        else:
                            print("Matrix not invertible")

                    elif choice_matrix == 5:
                        matrix = define_matrix()
                        if matrix.shape[0] == matrix.shape[1]:
                            print(f"Result:\n{eigen_value(matrix)}")
                        else:
                            print("Input Square Matrix")

                    elif choice_matrix == 6:
                        break

                    else:
                        print("Invalid Input")


            elif choice_menu == 4:
                while True:
                    print('Select Operation')
                    print('1. Mean')
                    print('2. Median')
                    print('3. Mode')
                    print('4. Range')
                    print('5. Standard Deviation')
                    print('6. Quartile')
                    print('7. Inter Quartile Range')
                    print('8. Co-efficient of Variation')
                    print('9. Find Outliers')
                    print('10. Exit')

                    choice_stats = int(input("Enter choice: "))

                    if choice_stats == 1:

                        print('Result:')

            elif choice_menu == 5:
                print("Exiting program...")
                break

        except ValueError as e:
            print("Error:", e)


main()
