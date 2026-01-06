employees = [
    {"name": "Ajay", "age": 22, "salary": 25000},
    {"name": "Rahul", "age": 25, "salary": 40000},
    {"name": "Kiran", "age": 21, "salary": 30000}
]

# 1️⃣ Sort by salary (descending)
salary_desc = sorted(employees, key=lambda x: x["salary"], reverse=True)
print("Sorted by salary (descending):")
print(salary_desc)


# 2️⃣ Sort by age, then salary
age_then_salary = sorted(employees, key=lambda x: (x["age"], x["salary"]))
print("\nSorted by age, then salary:")
print(age_then_salary)


# 3️⃣ Dynamic user-defined sort keys
def custom_sort(data, keys, reverse_flags=None):
    """
    data: list of dictionaries
    keys: list of keys to sort by (e.g. ["age", "salary"])
    reverse_flags: list of booleans for descending order per key
                   (e.g. [False, True])
    """
    if reverse_flags is None:
        reverse_flags = [False] * len(keys)

    def sort_key(item):
        result = []
        for key, rev in zip(keys, reverse_flags):
            value = item[key]
            # Negate numeric values if descending is needed
            result.append(-value if rev and isinstance(value, (int, float)) else value)
        return tuple(result)

    return sorted(data, key=sort_key)


# Example dynamic usage
dynamic_sorted = custom_sort(
    employees,
    keys=["age", "salary"],
    reverse_flags=[False, True]  # age ascending, salary descending
)

print("\nDynamically sorted (age ↑, salary ↓):")
print(dynamic_sorted)
