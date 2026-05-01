user1 = int(input("Enter a number to print all odd numbers below it: "))
odd_numbers = [num for num in range(user1) if num % 2 != 0]
print(f"Odd numbers below {user1}: {odd_numbers}")
odd = (1, 927, 91, 4983, 123, 457, 789)
odd2 = (odd_numbers + list(odd))
print(f"Combined list of odd numbers with random odd numbers: {odd2}")

fruits = ["apple", "banana", "cherry", "date", "raspberry", "grape", "kiwi", "melon", "orange", "peach"]
capitalized_fruits = [fruit.capitalize() for fruit in fruits]
print(f"Capitalized fruits: {capitalized_fruits}")