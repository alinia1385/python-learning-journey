def calculate_factorial(n):
    factorial = 1
    for i in range(1, n + 1):
        factorial *= i  
    return factorial

def main():
    try:
        n = int(input("Enter a number: "))
        
        if n < 0:
            print("Error: Factorial is not defined for negative numbers.")
        else:
            result = calculate_factorial(n)
            print(f"Factorial of {n} = {result}")
            
    except ValueError:
        print("Error: Please enter a valid integer.")

if __name__ == "__main__":
    main()
