from dataclasses import dataclass, field
from errors import ParseError        
from typing import List


@dataclass
class DataStatement:
    filename:str

@dataclass
class FeatureStatement:
    features: List[str]


@dataclass
class TargetStatement:
    target: str


@dataclass
class ModelStatement:
    model_name:str

@dataclass
class TrainStatement:
    pass

@dataclass
class PredictStatement:
    pass

@dataclass
class EvaluateStatement:
    pass

@dataclass
class Program:
    statements: list = field(default_factory=list)


class Parser:
    def __init__(self, tokens):
        self.tokens = tokens
        self.pos = 0

    def current(self):
        if self.pos < len(self.tokens):
            return self.tokens[self.pos]
        return None


    def advance(self):
        self.pos += 1

    def expect(self, token_type, value=None):
        token = self.current()

        if token is None:
            raise ParseError(
                f"Syntax error: expected {token_type} but reached end of input"
            )

        if token.type != token_type:
            raise ParseError(
                f"Syntax error on line {token.line}: expected {token_type} "
                f"but got {token.type} ('{token.value}')"
            )

        if value is not None and token.value != value:
            raise ParseError(
                f"Syntax error on line {token.line}: expected '{value}' "
                f"but got '{token.value}'"
            )

        self.advance()
        return token

    def parse(self):
        return self.parse_program()

    def parse_program(self):
        self.expect("KEYWORD", "START")
        program = Program()

        program.statements.append(self.parse_data_statement())
        program.statements.append(self.parse_feature_statement())
        program.statements.append(self.parse_target_statement())
        program.statements.append(self.parse_model_statement())
        program.statements.append(self.parse_train_statement())
        program.statements.append(self.parse_predict_statement())
        program.statements.append(self.parse_evaluate_statement())

        self.expect("KEYWORD", "END")
        return program

    def parse_data_statement(self):
        self.expect("KEYWORD", "DATA")
        string_token = self.expect("STRING")
        return DataStatement(filename=string_token.value)

    def parse_feature_statement(self):
        self.expect("KEYWORD", "FEATURES")
        features = []

        first = self.expect("IDENTIFIER")
        features.append(first.value)

        while self.current() and self.current().type == "COMMA":
            self.advance()
            next_feature = self.expect("IDENTIFIER")
            features.append(next_feature.value)

        return FeatureStatement(features=features)


    

    def parse_target_statement(self):
        """<target_statement> ::= TARGET IDENTIFIER"""
        self.expect("KEYWORD", "TARGET")
        ident = self.expect("IDENTIFIER")
        return TargetStatement(target=ident.value)


    

    def parse_model_statement(self):
        """<model_statement> ::= MODEL IDENTIFIER_OR_KEYWORD"""
        self.expect("KEYWORD", "MODEL")
        model_token = self.current()

        if model_token is None or model_token.type not in ("KEYWORD", "IDENTIFIER"):
            raise ParseError(
                f"Syntax error: expected a model name after MODEL"
            )

        self.advance()
        return ModelStatement(model_name=model_token.value)



    def parse_train_statement(self):
        """<train_statement> ::= TRAIN"""
        self.expect("KEYWORD", "TRAIN")
        return TrainStatement()

    

    def parse_predict_statement(self):
        """<predict_statement> ::= PREDICT"""
        self.expect("KEYWORD", "PREDICT")
        return PredictStatement()

    

    def parse_evaluate_statement(self):
        """<evaluate_statement> ::= EVALUATE"""
        self.expect("KEYWORD", "EVALUATE")
        return EvaluateStatement()
