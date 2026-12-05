import statistics

numbers = []
with open("input.txt", "r") as source:
    data = source.readlines()
    numbers = [int(n.strip()) for n in data]

index_ids = {}
for n in numbers:
    if n in index_ids:
        index_ids[n] += 1
    else:
       index_ids[n]=1
sorted_ids = dict(sorted(index_ids.items(), key=lambda item: item[1], reverse=True))
print(sorted_ids)
