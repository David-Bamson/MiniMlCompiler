from ir_generator import IRInstruction
from optimizer import Optimizer

# A pretend IR with deliberate duplicates
ir_with_duplicates = [
    IRInstruction("LOAD_DATA", {"filename": "students.csv"}),
    IRInstruction("SELECT_FEATURES", {"features": ["a", "b"]}),
    IRInstruction("TRAIN_MODEL"),
    IRInstruction("TRAIN_MODEL"),   # duplicate
    IRInstruction("PREDICT"),
    IRInstruction("PREDICT"),       # duplicate
    IRInstruction("EVALUATE"),
]

print(f"Before optimization: {len(ir_with_duplicates)} instructions")
optimized = Optimizer(ir_with_duplicates).optimize()
print(f"After optimization:  {len(optimized)} instructions\n")

for i, instr in enumerate(optimized, start=1):
    print(f"  {i}. {instr}")