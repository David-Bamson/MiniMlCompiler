from symbol_table import SymbolTable
from errors import SemanticError  
from parser import (
    DataStatement,
    FeatureStatement,
    TargetStatement,
    ModelStatement,
    TrainStatement,
    PredictStatement,
    EvaluateStatement,
)


SUPPORTED_MODELS = ("DECISION_TREE", "LOGISTIC_REGRESSION")

class SemanticAnalyser:
    def __init__(self, ast):
        self.ast = ast
        self.symbol_table = SymbolTable()

        self.dispatch = {
            DataStatement:     self.check_data,
            FeatureStatement:  self.check_features,
            TargetStatement:   self.check_target,
            ModelStatement:    self.check_model,
            TrainStatement:    self.check_train,
            PredictStatement:  self.check_predict,
            EvaluateStatement: self.check_evaluate,
        }

    def analyse(self):
        for statement in self.ast.statements:
            self.check(statement)
        return self.symbol_table


    def check(self, statement):
        handler = self.dispatch.get(type(statement))
        if handler is None:
            raise SemanticError(
                f"Semantic error: Unknown statement type {type(statement).__name__}"
            )
        handler(statement)


    def check_data(self, statement):
        if not statement.filename or statement.filename.strip() == "":
            raise SemanticError("Semantic error: dataset filename cannot be empty")
        self.symbol_table.set("dataset", statement.filename)



    def check_features(self, statement):
        if not self.symbol_table.is_declared("dataset"):
            raise SemanticError("Semantic error: FEATURES declared before DATA")

        if len(statement.features) == 0:
            raise SemanticError("Semantic error: at least one feature must be specified")

        seen = set()
        for feature in statement.features:
            if feature in seen:
                raise SemanticError(f"Semantic error: duplicate feature '{feature}'")
            seen.add(feature)

        self.symbol_table.set("features", statement.features)



    def check_target(self, statement):
        if not self.symbol_table.is_declared("features"):
            raise SemanticError("Semantic error: TARGET declared before FEATURES")

        features = self.symbol_table.get("features")
        if statement.target in features:
            raise SemanticError(
                f"Semantic error: target '{statement.target}' cannot also be a feature"
            )

        self.symbol_table.set("target", statement.target)



    def check_model(self, statement):
        if statement.model_name not in SUPPORTED_MODELS:
            raise SemanticError(
                f"Semantic error: unsupported model '{statement.model_name}'. "
                f"Supported models are: {', '.join(SUPPORTED_MODELS)}"
            )
        self.symbol_table.set("model", statement.model_name)



    def check_train(self, statement):
        if not self.symbol_table.is_declared("model"):
            raise SemanticError("Semantic error: TRAIN called before MODEL declared")
        self.symbol_table.set("trained", True)



    def check_predict(self, statement):
        if not self.symbol_table.is_declared("trained"):
            raise SemanticError("Semantic error: PREDICT called before TRAIN")
        self.symbol_table.set("predicted", True)


    def check_evaluate(self, statement):
        if not self.symbol_table.is_declared("predicted"):
            raise SemanticError("Semantic error: EVALUATE called before PREDICT")
        self.symbol_table.set("evaluated", True)
    