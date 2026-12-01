
from itertools import product

# Evaluate propositional logic expression
def evaluate(expr, assignment):
    if isinstance(expr, str):
        return assignment[expr]

    op = expr[0]

    if op == "NOT":
        return not evaluate(expr[1], assignment)

    elif op == "AND":
        return evaluate(expr[1], assignment) and evaluate(expr[2], assignment)

    elif op == "OR":
        return evaluate(expr[1], assignment) or evaluate(expr[2], assignment)

    elif op == "IMPLIES":
        return not evaluate(expr[1], assignment) or evaluate(expr[2], assignment)

    elif op == "IFF":
        return evaluate(expr[1], assignment) == evaluate(expr[2], assignment)


# Extract propositional symbols
def extract_symbols(kb, query):
    symbols = set()

    def collect(expr):
        if isinstance(expr, str):
            symbols.add(expr)
        else:
            for item in expr[1:]:
                collect(item)

    for statement in kb:
        collect(statement)

    collect(query)
    return sorted(symbols)


# Parse input expression
def parse(expr):
    expr = expr.strip()

    if expr.startswith("NOT "):
        return ("NOT", parse(expr[4:]))

    for op in ["IMPLIES", "IFF", "OR", "AND"]:
        if op in expr:
            left, right = expr.split(op, 1)
            return (op, parse(left), parse(right))

    return expr.strip()


# Check entailment
def check_entailment(kb, query):
    symbols = extract_symbols(kb, query)

    for values in product([False, True], repeat=len(symbols)):
        assignment = dict(zip(symbols, values))

        kb_value = all(evaluate(s, assignment) for s in kb)

        if kb_value:
            query_value = evaluate(query, assignment)

            if not query_value:
                print("\nNOT ENTAILED")
                print("Counterexample:")
                for symbol, value in assignment.items():
                    print(symbol, "=", value)
                return

    print("\nENTAILED")


# Main program
print("PROPOSITIONAL LOGIC ENTAILMENT CHECKER")
print("--------------------------------------")

n = int(input("Enter number of statements in KB: "))

kb = []

print("\nEnter KB statements:")
for i in range(n):
    statement = input("Statement " + str(i + 1) + ": ")
    kb.append(parse(statement))

query = parse(input("\nEnter Query: "))

print("\nKnowledge Base:", kb)
print("Query:", query)

check_entailment(kb, query)
