import itertools

from my_func import f


# test x
x_fictive = True
for y, z in itertools.product((0, 1), repeat=2):
    if f(0, y, z) != f(1, y, z):
        x_fictive = False
        break

print(f"x is{'' if x_fictive else ' not'} fictive")

# test y
y_fictive = True
for x, z in itertools.product((0, 1), repeat=2):
    if f(x, 0, z) != f(x, 1, z):
        y_fictive = False
        break

print(f"y is{'' if y_fictive else ' not'} fictive")

# test z
z_fictive = True
for x, y in itertools.product((0, 1), repeat=2):
    if f(x, y, 0) != f(x, y, 1):
        z_fictive = False
        break

print(f"z is{'' if z_fictive else ' not'} fictive")
