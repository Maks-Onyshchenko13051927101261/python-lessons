# task_1
st = "as 23 fdfdg544"

digits = []
for char in st:
    if char.isdigit():
        digits.append(char)

print(",".join(digits))

st = "as 23 fdfdg544"

print(",".join(char for char in st if char.isdigit()))
