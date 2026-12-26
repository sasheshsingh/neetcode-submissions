def is_truthy(value) -> str:
    tp = type(value)
    if not value:
        return "Falsy"
    if tp == bool:
        return "Truthy"
    if tp == int:
        return "Truthy"
    if tp == float:
        return "Truthy"
    if tp == str:
        return "Truthy"
        
    return "Falsy"




# don't modify code below this line
print(0, "is", is_truthy(0))
print(10, "is", is_truthy(10))

print(0.0, "is", is_truthy(0.0))
print(10.0, "is", is_truthy(10.0))

print("empty str", "is", is_truthy(""))
print("non-empty str", "is", is_truthy("non-empty str"))
