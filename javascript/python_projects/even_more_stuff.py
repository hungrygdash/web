# How many numbers we want to see
steps = 7

# The first two starting numbers
first = 0
second = 1

print("Starting numbers:", first, "and", second)
print("-" * 35)

for step in range (1, steps + 1):
  # Add the last two numbers together
  next_num = first + second

  # Show the math happening right now!
  print(f"Step {step}: {first} + {second} = {next_num}")

  # Shift the numbers foward for the next turn
  first = second
  second = next_num