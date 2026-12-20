import math


def is_prime(n):
    if n < 2:
        return False
    for i in range(2, int(math.sqrt(n)) + 1):
        if n % i == 0:
            return False
    return True


def filter_primes(numbers):
    return [num for num in numbers if is_prime(num)]


def main():
    numbers = [2, 3, 4, 5, 10, 13, 17, 20, 23, 25, 29]
    print(f"Original numbers: {numbers}")

    primes = filter_primes(numbers)
    print(f"Filtered prime numbers: {primes}")


if __name__ == "__main__":
    main()
