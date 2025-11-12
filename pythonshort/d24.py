from itertools import chain
a = [1, 2]
b = [3, 4]

for x in chain(a, b):
  print(x)