def fibonacci():
    fib_numbers = [1]
    sequence = int(input('Enter number of sequence: '))
    for x in range(1, sequence):
        if len(fib_numbers) == 1:
            fib_numbers.append(2)
        else:
            fib_numbers.append(fib_numbers[x-1]  + fib_numbers[x-2])
    print(fib_numbers)
fibonacci()
