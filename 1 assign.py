
# 1) Recursive Factorial
def factorial(n):
    if n < 0:
        raise ValueError("Invalid input: n must be ≥ 0")
    if n == 0 or n == 1:
        return 1
    return n * factorial(n - 1)
print(factorial(7))


# Naive Recursive Fibonacci
def fib_naive(n):
    if n <= 1:
        return n
    return fib_naive(n-1) + fib_naive(n-2)
print(fib_naive(7))


# # Memoized Recursive Fibonacci
memo = {}
def fib_memo(n):
    if n in memo:
        return memo[n]
    if n <= 1:
        memo[n] = n
    else:
        memo[n] = fib_memo(n-1) + fib_memo(n-2)
    return memo[n]
print(fib_memo(7))


# 2) Binary search
def binarySearch(arr, key, low, high):
    if low > high:
        return -1  # Not found
    mid = (low + high) // 2
    if arr[mid] == key:
        return mid
    elif arr[mid] > key:
        return binarySearch(arr, key, low, mid - 1)
    else:
        return binarySearch(arr, key, mid + 1, high)


# Test
arr = [1, 3, 5, 7, 9, 11, 13]
print("Search 7:", binarySearch(arr, 7, 0, len(arr)-1))   # Expected index 3
print("Search 11:", binarySearch(arr, 11, 0, len(arr)-1))   # Expected -1

