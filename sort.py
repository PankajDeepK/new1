# Python program to sort 10 numbers entered by the user

# Step 1: Prompt the user to enter 10 numbers
numbers = []
print("Enter 10 numbers:")

for i in range(10):
    num = float(input(f"Number {i+1}: "))
    numbers.append(num)

# Step 2: Sort the numbers in ascending order
numbers.sort()

# Step 3: Print the sorted numbers
print("Sorted numbers:")
for num in numbers:
    print(num)
