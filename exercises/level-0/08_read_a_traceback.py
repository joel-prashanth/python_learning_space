# We can only concatenate 2 strings, but not a string and a float together.
# It fails on Line 2 right when the function returns a result. add_prices(a,b) function is the function failing.
# I would change the return statement by converting b to str(b) to facilitate concatenation




def add_prices(a, b):
    return float(a) + float(b)


def checkout(price, tax):
    return add_prices(price, tax)


print(checkout("40", 2.5))
