
def unify(x, y, theta={}):
    if theta is None:
        return None

    if x == y:
        return theta

    if isinstance(x, str) and x.islower():
        theta[x] = y
        return theta

    if isinstance(y, str) and y.islower():
        theta[y] = x
        return theta

    if isinstance(x, list) and isinstance(y, list) and len(x) == len(y):
        for a, b in zip(x, y):
            theta = unify(a, b, theta)
            if theta is None:
                return None
        return theta

    return None


x = ['Parent', 'Ram', 'y']
y = ['Parent', 'Ram', 'Sam']

result = unify(x, y)

if result is not None:
    print("Unification Successful")
    print("Substitution:", result)
else:
    print("Unification Failed")
