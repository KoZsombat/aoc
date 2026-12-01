file = open("input.txt", "r")
list = []

for row in file:
  list.append(int(row.strip()))

hashmap = {}

for item in list:
  if item not in hashmap:
    hashmap[item] = 1
  else:
    hashmap[item] += 1

res_first = 1
res_second = 1

for key in sorted(hashmap, key=hashmap.get, reverse=True)[:3]:
  res_first *= key

for key in sorted(hashmap, key=hashmap.get, reverse=False)[:3]:
  res_second *= key

print(res_first, res_second)
