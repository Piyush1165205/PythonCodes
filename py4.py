import time

# Iterative function
def find_factorial_loop(n):
    result = 1
    for i in range(1, n + 1):
        result = result * i
    return result

# Recursive function
def find_factorial_recursive(n):
    if n == 1 or n == 0:
        return 1
    else:
        return n * find_factorial_recursive(n - 1)

# Number to test
num = 10

# Test loop method
start_time = time.time()
find_factorial_loop(num)
end_time = time.time()
loop_duration = end_time - start_time

# Test recursive method
start_time = time.time()
find_factorial_recursive(num)
end_time = time.time()
recursive_duration = end_time - start_time

# Print results
print("Factorial of", num, "is:", find_factorial_loop(num))
print("Time taken by Loop Method :",
      format(loop_duration, '.6f'), "seconds")
print("Time taken by Recursion Method :",
      format(recursive_duration, '.6f'), "seconds")