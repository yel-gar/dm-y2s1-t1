import itertools

from tabulate import tabulate
from my_func import f


data = []

for x, y, z in itertools.product((False, True), repeat=3):
    data.append((x, y, z, f(x, y, z)))


for i in range(len(data)):
    data[i] = tuple(map(int, data[i]))

print(tabulate(data, ["x", "y", "z", "f"]))
