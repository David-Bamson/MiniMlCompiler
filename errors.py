class CompilerError(Exception):
    pass

class LexicalError(CompilerError):
    pass

class ParseError(CompilerError):
    pass

class SemanticError(CompilerError):
    pass

class CodegenError(CompilerError):
    pass

class ExecutionError(CompilerError):
    pass