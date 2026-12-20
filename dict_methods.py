# Day 1: dictionary methods, list of dicts, and the "best so far" pattern

marks = {"a": 90, "b": 94, "c": 85}

print(marks.keys())
total = sum(marks.values())
print(total)                      # 269
for name, m in marks.items():
    print(name, "scored", m)
print(marks.get("d", 0))          # 0, no KeyError for a missing key


def top_student(marks):
    """Return the name with the highest marks."""
    best_name = ""
    best_marks = 0
    for name, m in marks.items():
        if m > best_marks:
            best_marks = m
            best_name = name
    return best_name


print(top_student(marks))         # b

# A list of dictionaries: loop one student at a time
stu = [{"name": "a", "marks": 90}, {"name": "b", "marks": 94}]


def to_dict(stu):
    """Build {name: marks} from a list of student dicts."""
    result = {}
    for s in stu:
        result[s["name"]] = s["marks"]
    return result


def names_above(stu, limit):
    """Return the names of students with marks above limit."""
    names = []
    for s in stu:
        if s["marks"] > limit:
            names.append(s["name"])
    return names


def average(stu):
    total = 0
    for s in stu:
        total = total + s["marks"]
    return total / len(stu)


print(to_dict(stu))               # {'a': 90, 'b': 94}
print(names_above(stu, 91))       # ['b']
print(average(stu))               # 92.0
