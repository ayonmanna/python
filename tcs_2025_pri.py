def find_primes(start, end):
    primes = []
    for num in range(start, end + 1):
        if num > 1:  # 0 and 1 are not prime
            for i in range(2, num):
                if num % i == 0:
                    break
            else:
                primes.append(num)
    return sum(primes) 

# Example usage
print(find_primes(2, 10))
