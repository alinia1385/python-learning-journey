def rotate_right(numbers, steps):
    if not numbers:
        return []
    
    new_list = numbers.copy()
    steps = steps % len(numbers)
    
    for _ in range(steps):
        last_element = new_list.pop() 
        new_list.insert(0, last_element)
        
    return new_list


def main():
    numbers = [1, 2, 3, 4, 5]
    print("Original list:", numbers)

    try:
        steps = int(input("Enter number of rotation steps (k): "))

        rotated_numbers = rotate_right(numbers, steps)
        print("Rotated list:", rotated_numbers)

    except ValueError:
        print("Error: Please enter a valid integer for steps.")


if __name__ == "__main__":
    main()