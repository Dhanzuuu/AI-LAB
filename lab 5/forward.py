
facts = ["Infection(Ravi)", "SoreThroat(Ravi)"]

rules = [
    (["Infection(Ravi)"], "Fever(Ravi)"),
    (["SoreThroat(Ravi)"], "Cough(Ravi)"),
    (["Fever(Ravi)", "Cough(Ravi)"], "Flu(Ravi)")
]

goal = "Flu(Ravi)"

def forward_chaining(facts, rules, goal):
    while True:
        new = False

        for conditions, result in rules:
            if all(c in facts for c in conditions):
                if result not in facts:
                    facts.append(result)
                    print("Derived:", result)
                    new = True

        if goal in facts:
            return True

        if not new:
            return False

if forward_chaining(facts, rules, goal):
    print("Goal Proved:", goal)
else:
    print("Goal Not Proved")
