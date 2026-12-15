from dataclasses import dataclass, field
from errors import CodegenError 
from parser import (
    DataStatement,
    FeatureStatement,
    TargetStatement,
    ModelStatement,
    TrainStatement,
    PredictStatement,
    EvaluateStatement,
)



@dataclass
class IRInstruction:
    op: str
    args: dict = field(default_factory=dict)


class IRGenerator: 
    def __init__(self, ast):
        self.ast = ast
        self.instructions = []
        self.dispatch = {
            DataStatement:     self.gen_data,
            FeatureStatement:  self.gen_features,
            TargetStatement:   self.gen_target,
            ModelStatement:    self.gen_model,
            TrainStatement:    self.gen_train,
            PredictStatement:  self.gen_predict,
            EvaluateStatement: self.gen_evaluate,   
        }


    def generate(self):
        for statement in self.ast.statements:
            handler = self.dispatch.get(type(statement))
            if handler is None:
                raise CodegenError(
                    f"IR error: unknown statement type {type(statement).__name__}"
                )

            instruction = handler(statement)
            self.instructions.append(instruction)
        return self.instructions


    def gen_data(self, statement):
        return IRInstruction("LOAD_DATA", {"filename": statement.filename})

    def gen_features(self, statement):
        return IRInstruction("SELECT_FEATURES", {"features": statement.features})

    def gen_target(self, statement):
        return IRInstruction("SET_TARGET", {"target": statement.target})

    def gen_model(self, statement):
        return IRInstruction("INIT_MODEL", {"model": statement.model_name})

    def gen_train(self, statement):
        return IRInstruction("TRAIN_MODEL")

    def gen_predict(self, statement):
        return IRInstruction("PREDICT")

    def gen_evaluate(self, statement):
        return IRInstruction("EVALUATE")