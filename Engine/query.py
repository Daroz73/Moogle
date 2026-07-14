from Engine.utils import Utils

class Query:
    def __init__(self, query:str):
        self.a: float = 0.4 # suavizador
        self.terms:dict[str, int] = Utils.count_words(Utils.div_in_words(query) if query else [])
        self.max_freq:int = max(self.terms.values()) if len(self.terms) > 0 else 0