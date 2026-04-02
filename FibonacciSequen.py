
upper_limit = int(input("Enter a number: "))

fibonacci_sequence = [0, 1]
while True:
    next_value = fibonacci_sequence[-1] + fibonacci_sequence[-2]
    if next_value > upper_limit:
        break
    fibonacci_sequence.append(next_value)

print("Fibonacci sequence:", ', '.join(map(str, fibonacci_sequence)))