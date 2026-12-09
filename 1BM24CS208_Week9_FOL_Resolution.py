
# Resolution with Unification

def unify(a, b):
    sub = {}

    for x, y in zip(a, b):
        if x == y:
            continue
        if x.islower() and len(x) == 1:
            sub[x] = y
        elif y.islower() and len(y) == 1:
            sub[y] = x
        else:
            return None

    return sub


def resolve(c1, c2):
    for i, a in enumerate(c1):
        for j, b in enumerate(c2):

            if a[0] == b[0] or a[1] != b[1]:
                continue

            sub = unify(a[2], b[2])

            if sub is not None:
                result = [x for k, x in enumerate(c1) if k != i]
                result += [x for k, x in enumerate(c2) if k != j]

                result = [
                    (s, p, tuple(sub.get(x, x) for x in args))
                    for s, p, args in result
                ]
                return result

    return None


# CNF Knowledge Base
C1 = [("-", "Food", ("x",)),
      ("+", "Likes", ("John", "x"))]

C2 = [("-", "Eats", ("y", "z")),
      ("+", "Killed", ("y",)),
      ("+", "Food", ("z",))]

C3 = [("+", "Eats", ("Anil", "Peanuts"))]

C4 = [("+", "Alive", ("Anil",))]

C5 = [("-", "Alive", ("x",)),
      ("-", "Killed", ("x",))]

# Negated Query
C6 = [("-", "Likes", ("John", "Peanuts"))]

print("1. Knowledge Base converted to CNF")
print("2. Negated Query:", C6)

# Resolution steps
R1 = resolve(C1, C6)
print("3. First Resolvent:", R1)

R2 = resolve(C2, C3)
print("4. Second Resolvent:", R2)

R3 = resolve(R2, R1)
print("5. Third Resolvent:", R3)

R4 = resolve(C5, C4)
print("6. Fourth Resolvent:", R4)

R5 = resolve(R3, R4)
print("7. Final Resolvent:", R5)

if R5 == []:
    print("8. Empty Clause Obtained")
    print("Result: John Likes Peanuts - Proved")
