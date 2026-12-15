from lexer import tokenize
from parser import Parser

sample_program = """
START
DATA "students.csv"
FEATURES attendance, reading_hours
TARGET performance
MODEL DECISION_TREE
TRAIN
PREDICT
EVALUATE
END
"""

tokens = tokenize(sample_program)

print("=== Tokens from lexer ===")
for i, t in enumerate(tokens):
    print(f"  {i}: {t}")
print("=========================\n")


parser = Parser(tokens)
ast = parser.parse()

print("Parsing successful!\n")
print(f"Program has {len(ast.statements)} statements:\n")
for stmt in ast.statements:
    print(f"  {stmt}")