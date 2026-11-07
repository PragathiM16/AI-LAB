
from itertools import product

def implies(a, b):
    return (not a) or b

def KB(P, Q, R):
    return (implies(Q, P) and
            implies(P, not Q) and
            (Q or R))

def query1(P, Q, R):
    return R

def query2(P, Q, R):
    return implies(R, P)

def query3(P, Q, R):
    return implies(Q, R)

def TF(value):
    return "T" if value else "F"

print("FINAL TRUTH TABLE")
print("P Q R | KB | R | R->P | Q->R")

for P, Q, R in product([True, False], repeat=3):
    print(
        TF(P), TF(Q), TF(R), "|",
        TF(KB(P, Q, R)), "|",
        TF(query1(P, Q, R)), "|",
        TF(query2(P, Q, R)), "|",
        TF(query3(P, Q, R))
    )                           

def entails(query):
    for P, Q, R in product([True, False], repeat=3):
        if KB(P, Q, R) and not query(P, Q, R):
            return False
    return True

print("\nENTAILMENT RESULTS")
print("R:", "Entailed" if entails(query1) else "Not Entailed")
print("R->P:", "Entailed" if entails(query2) else "Not Entailed")
print("Q->R:", "Entailed" if entails(query3) else "Not Entailed")
                                  




