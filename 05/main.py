import math

with open("input.txt", "r") as f:
  l = f.read().strip().split(" ")

nums = set([0])

def action(op, value):
  op = op.replace("[", "").replace("]", "")
  if (len(op) == 1):
    return int(f"{value}{op}")
  match op[0]:
    case "*":
      return value * int(op[1])
    case "/":
      return math.floor(value / int(op[1]))
  match op:
    case "oct":
      return int(oct(value).replace("0o", ""))
    case "bksp":
      if (len(str(value)) == 1):
        return 0
      digits = list(str(value))
      digits.pop()
      return int("".join(digits))
  replace = op.split("->")
  return int(str(value).replace(replace[0], replace[1]))

def run(value, left):
  if (left == 0): return
  for op in l:
    newValue = action(op, value)
    nums.add(newValue)
    run(newValue, left - 1)

run(0, 3)

print(sum(nums))
