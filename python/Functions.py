
prices = [500, 1200, 800, 2500, 300]


def apply_discount(price, discount=10):
    return price - (price * discount / 100)

print("apply_discount(1000) ->", apply_discount(1000))
print("apply_discount(1000, 25) ->", apply_discount(1000, 25))


def total(*args):
    return sum(args)

print("total(5, 10, 15) ->", total(5, 10, 15))


def describe(**kwargs):
    for key, value in kwargs.items():
        print(key, value)

describe(name="Vijay", age=28)


above = [p for p in prices if p > 1000]
print("Above 1000:", above)


gst = list(map(lambda p: round(p * 1.18, 2), prices))
print("With GST:", gst)


below = list(filter(lambda p: p < 1000, prices))
print("Below 1000:", below)