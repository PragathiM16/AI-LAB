
# Initial Knowledge Base
facts = [
    ("American", "Robert"),
    ("Missile", "T1"),
    ("Owns", "A", "T1"),
    ("Enemy", "A", "America")
]

rules = [
    ([("Missile", "x")], ("Weapon", "x")),
    ([("Missile", "x"), ("Owns", "A", "x")],
     ("Sells", "Robert", "x", "A")),
    ([("Enemy", "x", "America")], ("Hostile", "x")),
    ([("American", "p"), ("Weapon", "q"),
      ("Sells", "p", "q", "r"), ("Hostile", "r")],
     ("Criminal", "p"))
]

variables = {"x", "p", "q", "r"}

# Match facts with rule conditions
def match(conditions, env):
    if not conditions:
        return [env]

    pattern = conditions[0]
    results = []

    for fact in facts:
        if pattern[0] != fact[0]:
            continue

        new_env = env.copy()

        for a, b in zip(pattern[1:], fact[1:]):
            if a in variables:
                if a in new_env and new_env[a] != b:
                    break
                new_env[a] = b
            elif a != b:
                break
        else:
            results += match(conditions[1:], new_env)

    return results

print("Initial Knowledge Base:")
for f in facts:
    print(f)

# Forward Chaining
while True:
    new = []

    for conditions, conclusion in rules:
        for env in match(conditions, {}):
            result = tuple(env.get(x, x) for x in conclusion)

            if result not in facts and result not in new:
                new.append(result)

    if not new:
        break

    for f in new:
        print("Derived:", f)

    facts.extend(new)

print("\nFinal Result: Criminal(Robert)")

