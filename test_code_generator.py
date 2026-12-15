from lexer import tokenize
from parser import Parser
from semantic import SemanticAnalyser
from ir_generator import IRGenerator
from optimizer import Optimizer
from code_generator import CodeGenerator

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
optimized = Optimizer(ir).optimize()
python_code = CodeGenerator(optimized).generate()

# Save to a file
with open("generated_program.py", "w") as f:
    f.write(python_code)

print("Generated Python code:\n")
print(python_code)