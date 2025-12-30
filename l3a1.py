def print_no(n):
    if n == 0:
        return
    print_no(n - 1)
    print(n, end=" ")

def fraction(n):
    if n == 1:
        return 1
    return n * fraction(n - 1)

def sum_n(n):
    if n == 0:
        return 0 
    return n + sum_n(n - 1)

def reverse(s):
    if s == "":
        return s
    return reverse(s[1:]) + s[0]

def find_max(arr, n):
    if n == 1:
        return arr[0]
    return max(arr[n - 1], find_max(arr, n - 1))

def fibonacci(n):
    if n <= 1:
        return n 
    return fibonacci(n - 1) + fibonacci(n - 2)

n = 5
arr = [12, 5, 80, 14, 6, 7]
text = "SPACE"

print("Print Numbers: ")
print_no(n)

print("\n\nFactorial of ",n,":", fraction(n))

print("Sum of first", n, "numbers: ", sum_n(n))

print("Reversed string: ", reverse(text))

print("Maximum element in array:", find_max(arr, len(arr)))

print("Fibonacci of",n,":", fibonacci(n))
