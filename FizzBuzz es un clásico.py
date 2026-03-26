def main():
    for i in range(1, 51):
        # Regla: múltiplos de 3 => "Fizz", de 5 => "Buzz", de ambos => "FizzBuzz"
        if i % 15 == 0:
            print("FizzBuzz")
        elif i % 3 == 0:
            print("Fizz")
        elif i % 5 == 0:
            print("Buzz")
        else:
            print(i)


if __name__ == "__main__":
    main()
