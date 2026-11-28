
def parse(s):
    s = s.strip()
    if '(' not in s:
        return s
    name, args = s.split('(', 1)
    args = args[:-1]
    result = []
    depth = 0
    start = 0

    for i, c in enumerate(args):
        if c == '(':
            depth += 1
        elif c == ')':
            depth -= 1
        elif c == ',' and depth == 0:
            result.append(parse(args[start:i]))
            start = i + 1

    result.append(parse(args[start:]))
    return (name.strip(), result)


def subst(x, theta):
    if isinstance(x, str):
        while x in theta:
            x = theta[x]
        return x
    return (x[0], [subst(a, theta) for a in x[1]])


def occurs(v, x, theta):
    x = subst(x, theta)
    if x == v:
        return True
    if isinstance(x, tuple):
        return any(occurs(v, a, theta) for a in x[1])
    return False


def unify(x, y, theta):
    x, y = subst(x, theta), subst(y, theta)

    if x == y:
        return theta

    if isinstance(x, str) and x.islower():
        if occurs(x, y, theta):
            return None
        theta[x] = y
        return theta

    if isinstance(y, str) and y.islower():
        if occurs(y, x, theta):
            return None
        theta[y] = x
        return theta

    if isinstance(x, tuple) and isinstance(y, tuple):
        if x[0] != y[0] or len(x[1]) != len(y[1]):
            return None

        for a, b in zip(x[1], y[1]):
            theta = unify(a, b, theta)
            if theta is None:
                return None
        return theta

    return None


pairs = [
    ("Knows(x,y)", "Knows(Ravi,Sita)"),
    ("P(f(x),y)", "P(f(Ram),Sita)"),
    ("P(x1,x)", "P(Ram,y)"),
    ("P(f(x),g(y))", "P(f(Ram),g(Sita))"),
    ("P(x)", "P(f(x))")
]

for a, b in pairs:
    result = unify(parse(a), parse(b), {})
    print("\n", a, "and", b)
    if result is None:
        print("Unification Failed")
    else:
        print("Unification Successful:", result)
