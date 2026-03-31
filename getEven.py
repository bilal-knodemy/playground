def get_even_numbers(nums):
    """Return a list of even numbers from the input list"""
    return [n for n in nums if n % 2 == 0]

# Example usage:
numbers = [1, 2, 3, 4, 5, 6, 7, 8]
evens = get_even_numbers(numbers)
print(evens)  # Output: [2, 4, 6, 8]