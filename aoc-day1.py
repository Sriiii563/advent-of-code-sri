numbers = []
counts = {}
for num in numbers:
    counts[num] = counts.get(num, 0) + 1

# Sort unique numbers by their count in descending order and slice the top 3
top_3_numbers = sorted(counts, key=counts.get, reverse=True)[:3]

print(top_3_numbers)

prod = 1
for i in top_3_numbers :
  prod = prod * i
print(prod)


bot_3_numbers = sorted(counts, key=counts.get, reverse=False)[:3]
print(bot_3_numbers)

prod = 1
for i in bot_3_numbers :
  prod = prod * i
print(prod)