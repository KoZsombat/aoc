f = open("input.txt", "r")
string = ""

colors = ["r", "o", "y", "g", "b", "v"]

for row in f:
  string = row.strip()

list = ["r"]

for char in string:
  list.append(char)

def sum(list):
  sum = 0
  for idx in range(len(list) - 1):
    id1 = colors.index(list[idx])
    id2 = colors.index(list[idx + 1])
    if (id1 < id2):
      sum += id2-id1
    else:
      sum += 6 - id1 + id2
  return sum

def sort(list):
  offset = 0
  for idx in range(len(list) - 1):
    best = colors[0]
    if best in list[idx+1:]:
      if (list[idx] == best): 
        continue
      temp = list[idx]
      bestId = list.index(best, idx + 1)
      list[idx] = list[bestId]
      list[bestId] = temp
    else:
      if (list[idx] == best): 
        continue
      for offset in range(1, len(colors) + 1):
        best = colors[len(colors) - offset]
        if best in list[idx+1:]:
          break
      if (list[idx] == best): 
        continue
      temp = list[idx]
      bestId = list.index(best, idx + 1)
      list[idx] = list[bestId]
      list[bestId] = temp
  return list

print(f"First answer: {sum(list)}")
print(f"Second answer: {sum(sort(list))}")
