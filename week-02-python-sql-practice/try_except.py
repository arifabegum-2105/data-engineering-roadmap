# Day 3: try / except (catch only the error you name)

marks = {"a": 90, "b": 94}

try:
    print(marks["d"])
except KeyError:
    print("not found")

try:
    n = int("abc")
    print("done")
except ValueError:
    print("invalid number")


def safe_divide(a, b):
    """Return a / b, or 0 if b is 0."""
    try:
        return a / b
    except ZeroDivisionError:
        return 0


print(safe_divide(10, 2))    # 5.0
print(safe_divide(10, 0))    # 0
