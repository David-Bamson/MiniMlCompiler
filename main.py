import sys

from lexer import tokenize
from parser import Parser
from semantic import SemanticAnalyser
from ir_generator import IRGenerator
from optimizer import Optimizer
from code_generator import CodeGenerator
from executor import execute
from errors import CompilerError


def compile_file(source_path, output_path="generated_program.py"):
    print(f"[1/7] Reading source from {source_path}")
    with open(source_path) as f:
        source = f.read()

    print("[2/7] Lexical Analysis")
    tokens = tokenize(source)

    print("[3/7] Syntax Analysis")
    ast = Parser(tokens).parse()

    print("[4/7] Semantic Analysis")
    SemanticAnalyser(ast).analyse()

    print("[5/7] Intermediate code generation")
    ir = IRGenerator(ast).generate()

    print("[6/7] Optimisation")
    optimized = Optimizer(ir).optimize()

    print(f"[7/7] Python code generation -> {output_path}")
    python_code = CodeGenerator(optimized).generate()

    with open(output_path, "w") as f:
        f.write(python_code)


    print("\nCompilation complete.\n")
    return output_path


def main():
    if len(sys.argv) < 2:
        print("Usage: py main.py <source.miniml> [--run]")
        sys.exit(1)

    source_path = sys.argv[1]
    should_run = "--run" in sys.argv

    try:
        output_path = compile_file(source_path)

        if should_run:
            print("Executing generated program...\n")
            output = execute(output_path)
            print(output)

    except CompilerError as e:
        print(f"\nError ({type(e).__name__}): {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()