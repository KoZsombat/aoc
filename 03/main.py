with open('input.txt', 'r') as f:
  l = [list(s) for s in f.read().splitlines()]

firstCount = 0
secondCount = 0

for row in range(len(l)):
  for col in range(len(l[row])):
    if (l[row][col] == "#"):
      for col2 in range(col + 1, len(l[row])):
        if (l[row][col2] == "#"):
          for row2 in range(row + 1, len(l)):
            if (l[row2][col] == "#"):
              if (l[row2][col2] == "#" and row2 - row == col2 - col):
                firstCount += 1
                secondCount += 1

for row in range(len(l)):
  for col in range(len(l[row])):
    if (l[row][col] == "#"):
      for col2 in range(col + 1, len(l[row])):
        for row2 in range(row + 1, len(l)):
          if (l[row2][col2] == "#"):
            diffRow = row2-row
            diffCol = col2-col
            p1Col = col + diffRow * -1
            p1Row = row + diffCol
            p2Col = p1Col + diffCol
            p2Row = p1Row + diffRow
            if (0 <= p1Row < len(l) and 0 <= p1Col < len(l[p1Row]) and 0 <= p2Row < len(l) and 0 <= p2Col < len(l[p2Row])):
              if (l[p1Row][p1Col] == "#" and l[p2Row][p2Col] == "#"):
                secondCount += 1

print(f"First: {firstCount}, second: {secondCount}")
