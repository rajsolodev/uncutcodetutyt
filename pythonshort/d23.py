names = ["Raj", "Simran", "Rahul"]
scores = [85, 90, 88]
for i, (name, score) in enumerate(zip(names, scores), start=1):
  print(f"{i}. {name} - {score}")
