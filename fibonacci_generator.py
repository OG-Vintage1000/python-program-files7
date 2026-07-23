def fibonacci(n):
    p = pp = 1
    for i in range(n):
        if i in [0, 1]:
            yield 1
        else:
            n = p + pp
            pp, p = p, n
            yield n
 
fibs = list(fibonacci(10))
print("Let's list the first 10 numbers in a Fibonacci sequence.")
print(fibs)

# Note: solution already available on NetAcad