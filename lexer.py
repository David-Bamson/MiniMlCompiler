from dataclasses import dataclass
from errors import LexicalError
import re



@dataclass
class Token:
    type: str
    value: str
    line: str

# Each tuple is (token_type, regex_pattern)
TOKEN_SPECIFICATIONS = [
    ("STRING",    r'"[^"]*"'),
    ("NUMBER",     r'\d+(\.\d+)?'),              
    ("IDENTIFIER", r'[A-Za-z_][A-Za-z0-9_]*'),   
    ("COMMA",      r','),
    ("NEWLINE",    r'\n'),
    ("SKIP",       r'[ \t]+'),
]

KEYWORDS = {
    "START", "END",
    "DATA", "FEATURES", "TARGET",
    "MODEL", "TRAIN", "PREDICT", "EVALUATE",
    "DECISION_TREE", "LOGISTIC_REGRESSION",
}

def tokenize(source_code):
    tokens = []
    pos = 0
    line = 1

    while pos < len(source_code):
        matched = False

        for token_type, pattern in TOKEN_SPECIFICATIONS:
            regex = re.compile(pattern)
            match = regex.match(source_code, pos)

            if match:
                value = match.group(0)

                if token_type == "SKIP":
                    pass

                elif token_type == "NEWLINE":
                    line += 1

                elif token_type == "IDENTIFIER" and value in KEYWORDS:
                    tokens.append(Token("KEYWORD", value, line))

                elif token_type == "STRING":
                    tokens.append(Token("STRING", value[1:-1], line))

                else:
                    tokens.append(Token(token_type, value, line))

                pos = match.end()
                matched = True
                break

        if not matched:
            raise LexicalError(
                f"Lexical error: unexpected character '{source_code[pos]}' on line {line}"
            )
    return tokens
                