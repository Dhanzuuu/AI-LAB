
def parse(s):
    name, args = s.strip().split('(', 1)
    return (name, [x.strip() for x in args[:-1].split(',')])

def unify(a, b, theta):
    if a[0] != b[0] or len(a[1]) != len(b[1]):
        return None

    t = dict(theta)
    for x, y in zip(a[1], b[1]):
        x, y = t.get(x, x), t.get(y, y)

        if x == y:
            continue
        elif x[0].islower():
            t[x] = y
        elif y[0].islower():
            t[y] = x
        else:
            return None
    return t

def match(prems, facts, theta):
    if not prems:
        return [theta]

    res = []
    for f in facts:
        t = unify(prems[0], f, theta)
        if t is not None:
            res += match(prems[1:], facts, t)
    return res

rules = [
    ([parse("SoreThroat(x)")], parse("Cough(x)")),
    ([parse("Infection(x)")], parse("Fever(x)")),
    ([parse("Fever(x)"), parse("Cough(x)")], parse("Flu(x)"))
]

facts = [
    parse("Infection(Ravi)"),
    parse("SoreThroat(Ravi)")
]

query = parse("Flu(Ravi)")

print("Knowledge Base (Initial):")
for f in facts:
    print(f[0] + "(" + ",".join(f[1]) + ")")

step = 1

while True:
    new_facts = []

    for prems, conc in rules:
        for t in match(prems, facts, {}):
            nf = (conc[0], [t.get(a, a) for a in conc[1]])

            if nf not in facts and nf not in new_facts:
                new_facts.append(nf)

    if not new_facts:
        break

    print("\nIteration", step, ":")
    for f in new_facts:
        print("New Fact:", f[0] + "(" + ",".join(f[1]) + ")")

    facts.extend(new_facts)
    step += 1

print("\nUpdated Knowledge Base:")
for i, f in enumerate(facts, 1):
    print(i, ".", f[0] + "(" + ",".join(f[1]) + ")")

print("\nQuery:", "Flu(Ravi)")
print("Status:", "SUCCESSFULLY PROVED" if query in facts else "NOT PROVED")
print("Total Iterations:", step - 1)
