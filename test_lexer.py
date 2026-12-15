from lexer import tokenize

sample_program = """START
DATA "students.csv"
FEATURES attendance, reading_hours
TARGET performance
MODEL DECISION_TREE
TRAIN
PREDICT
EVALUATE
END"""

tokens = tokenize(sample_program)

print(f"Produced {len(tokens)} tokens:\n")
for t in tokens:
    print(f"  Line {t.line:>2} | {t.type:<10} | {t.value!r}")