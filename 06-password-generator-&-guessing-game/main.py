import random
import string

def generate_password():
    try:
        length = int(input("Enter password length: "))
        if length <= 0:
            print("Error: Length must be greater than zero.")
            return

        chars = string.ascii_letters + string.digits + string.punctuation
        password = ""
        
        for _ in range(length):
            password += random.choice(chars)
            
        print(f"Generated Password: {password}")
        
    except ValueError:
        print("Error: Please enter a valid number for length.")

def play_guessing_game():
    number = random.randint(1, 100)
    print("\n--- Number Guessing Game (1 - 100) ---")
    print("You have 7 attempts.")

    for attempt in range(1, 8):
        try:
            guess = int(input(f"Attempt {attempt}/7 - Enter your guess: "))
            
            if guess == number:
                print("Congratulations! You guessed it right!")
                break
            elif guess < number:
                print("Go higher! (Try a larger number)")
            else:
                print("Go lower! (Try a smaller number)")
                
        except ValueError:
            print("Error: Please enter a valid integer.")
    else:
        print("Game Over! You ran out of attempts.")
        print(f"The correct number was: {number}")

def main():
    """Main menu to navigate between tools."""
    while True:
        print("\n----- Utility Hub Menu -----")
        print("1. Password Generator")
        print("2. Number Guessing Game")
        print("3. Exit")

        try:
            choice = int(input("Select an option (1-3): "))

            if choice == 1:
                generate_password()
            elif choice == 2:
                play_guessing_game()
            elif choice == 3:
                print("Thank you for using Utility Hub. Goodbye!")
                break
            else:
                print("Error: Invalid selection. Please choose 1-3.")
                
        except ValueError:
            print("Error: Please enter a valid number.")

if __name__ == "__main__":
    main()
