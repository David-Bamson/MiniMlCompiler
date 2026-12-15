from ir_generator import IRInstruction

class Optimizer:
    def __init__(self, ir):
        self.ir = ir

    def optimize(self):
        optimized = self.eliminate_duplicates(self.ir)
        return optimized

    def eliminate_duplicates(self, instructions):
        if not instructions:
            return instructions

        result = [instructions[0]]

        for instr in instructions[1:]:
            previous = result[-1]
            if instr.op == previous.op and instr.args == previous.args:
                continue
            result.append(instr)

        return result