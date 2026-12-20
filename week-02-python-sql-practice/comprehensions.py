# Day 2: list and dict comprehensions (the short form of loop + if + append)

stu = [{"name": "a", "marks": 90},
       {"name": "b", "marks": 94},
       {"name": "c", "marks": 85}]
nums = [1, 2, 3, 4, 5, 6]

# 1. All marks
print([s["marks"] for s in stu])                         # [90, 94, 85]

# 2. Names with marks above 90: long way, then short way
names = []
for s in stu:
    if s["marks"] > 90:
        names.append(s["name"])
print(names)                                             # ['b']
print([s["name"] for s in stu if s["marks"] > 90])       # ['b']

# 3. Marks plus 5
print([s["marks"] + 5 for s in stu])                     # [95, 99, 90]

# 4. Dict of name: marks
print({s["name"]: s["marks"] for s in stu})              # {'a': 90, 'b': 94, 'c': 85}

# 5. Squares of the even numbers
print([x * x for x in nums if x % 2 == 0])               # [4, 16, 36]
