import math

def is_prime(n):
    if n <= 1:
        return False
   
    for i in range(2, int(math.sqrt(n)) + 1):
        if n % i == 0:
            return False 
            
    return True  

def main():
    
        num = int(input("Enter a number to check: "))
        
        if is_prime(num):
            print(f"{num} is a Prime Number.")
        else:
            print(f"{num} is not a Prime Number.")
            
    except ValueError:
        print("Error: Please enter a valid integer.")

if __name__ == "__main__":
    main()
