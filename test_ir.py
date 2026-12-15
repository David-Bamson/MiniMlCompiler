from lexer import tokenize
from parser import Parser
from semantic import SemanticAnalyser
from ir_generator import IRGenerator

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
ast = Parser(tokens).parse()
SemanticAnalyser(ast).analyse()
ir = IRGenerator(ast).generate()

print(f"Generated {len(ir)} IR instructions:\n")
for i, instr in enumerate(ir, start=1):
    print(f"  {i}. {instr}")