import itertools

from my_func import f


data = []

for x, y, z in itertools.product((False, True), repeat=3):
    data.append((x, y, z, f(x, y, z)))


fdnf_text = ""
fcnf_text = ""
for x, y, z, r in data:
    if r:
        fdnf_text += f"v({'' if x else '-'}x&{'' if y else '-'}y&{'' if z else '-'}z)"
    else:
        fcnf_text += f"&({'-' if x else ''}xV{'-' if y else ''}yV{'-' if z else ''}z)"


print("FDNF:", fdnf_text[1:])
print("FCNF:", fcnf_text[1:])
