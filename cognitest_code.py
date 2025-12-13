def star_sum(M):
    """Calculate the star sum of the integer M."""
    M_str = str(M)
    total = 0
    # Sum all non-empty prefixes of M
    for i in range(1, len(M_str) + 1):
        total += int(M_str[:i])
    return total

def count_values(N):
    """Count how many values of M <= N have a star sum greater than N."""
    count = 0
    for M in range(1, N + 1):
        if star_sum(M) > N:
            count += 1
    return count

# Example usage
input1 = 5043
output = count_values(input1)
print(output)  # Output should be 11
