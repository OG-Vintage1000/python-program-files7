def make_multiplier(factor):
    strike = factor

    def inside(x):
        return x * strike
    return inside

times3 =  make_multiplier(3)
times10 = make_multiplier(10)

print("Example of closure: ")
print(times3(7))
print(times10(7))