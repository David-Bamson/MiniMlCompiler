from lexer import tokenize
from parser import Parser
from semantic import SemanticAnalyser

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
symbol_table = SemanticAnalyser(ast).analyse()

print("Semantic analysis passed!\n")
print(symbol_table)