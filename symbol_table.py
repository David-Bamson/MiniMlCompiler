class SymbolTable:
    def __init__(self):
        self.entries = {
            "dataset": None,
            "features": [],
            "target": None,
            "model": None,
            "trained": False,
            "predicted": False,
            "evaluated": False,
        }


    def set(self, key, value):
        self.entries[key] = value

    def get(self, key):
        return self.entries.get(key)

    def is_declared(self, key):
        value = self.entries.get(key)

        if value is None:
            return False
        
        if isinstance(value, list) and len(value) == 0:
            return False
        
        if isinstance(value, bool):
            return value
        
        return True

    def __repr__(self):
        return f"SymbolTable({self.entries})"