def negate(literal):
    if literal.startswith("~"):
        return literal[1:]
    return "~" + literal


def resolve(c1, c2):
    resolvents = set()

    for literal in c1:
        opposite = negate(literal)

        if opposite in c2:
            new_clause = (c1 - {literal}) | (c2 - {opposite})

            if not any(negate(x) in new_clause for x in new_clause):
                resolvents.add(frozenset(new_clause))

    return resolvents


def resolution(clauses):
    clauses = set(frozenset(c) for c in clauses)

    while True:
        new_clauses = set()

        clause_list = list(clauses)

        for i in range(len(clause_list)):
            for j in range(i + 1, len(clause_list)):
                c1 = clause_list[i]
                c2 = clause_list[j]

                resolvents = resolve(c1, c2)

                for r in resolvents:
                    if not r:
                        print("Empty clause derived")
                        print("Contradiction found")
                        return True

                    if r not in clauses:
                        new_clauses.add(r)

        if not new_clauses:
            print("No contradiction found")
            return False

        clauses.update(new_clauses)


# Given statements:
# V -> A
# (A AND O) -> G
# G -> T
# NOT V
# O

clauses = [
    {"~V", "A"},
    {"~A", "~O", "G"},
    {"~G", "T"},
    {"~V"},
    {"O"}
]

# To prove T, add its negation
clauses.append({"~T"})

result = resolution(clauses)

if result:
    print("T is proved")
else:
    print("T cannot be proved from the given facts")