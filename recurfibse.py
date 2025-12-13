def fibonacci(n):
    # Base case: return n for 0 or 1
    if n <= 1:
        return n
    else:
        # Recursive call for n-1 and n-2
        return fibonacci(n-1) + fibonacci(n-2)

# Test the function
n_terms = 3   # You can change this to generate more terms
print(f"Fibonacci series for {n_terms} terms:")
for i in range(n_terms):
    print(fibonacci(i), end=" ")
