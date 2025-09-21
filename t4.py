import itertools

from my_func import f


data = []

for x, y, z in itertools.product((False, True), repeat=3):
    data.append((x, y, z, f(x, y, z)))


data = [tuple(map(lambda a: int(not a), e)) for e in data]  # invert function and inputs to make dual function

# make new func using FDNF
func_text = ""
for x, y, z, r in data:
    if not r:
        continue

    func_text += f"v({'' if x else '-'}x&{'' if y else '-'}y&{'' if z else '-'}z)"


print(func_text[1:])  # leading v removal
