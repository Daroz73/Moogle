from Engine.utils import Utils
from pathlib import Path


class Document:
    def __init__(self, rute:str) -> None:
        self.words:dict[str, int] = {}
        self.content:str = ""
        self.name:str = ""
        self.tf:dict[str, float] = {}
        self.max_freq:int = 0
        self.loaded:bool = False
        try:
            with open(rute, 'r', encoding='utf-8') as doc:
                self.content = doc.read()
                self.words = Utils.count_words(Utils.div_in_words(self.content))
                self.name = Path(rute).stem
                self.max_freq = max(self.words.values())
                self._TF()
                self.loaded = True
        except Exception as e:
            print(f"No se pudo cargar el archivo {rute} : {e}")
    
    def _TF(self) -> None:
        for k in self.words:
            self.tf[k] = self.words[k] / self.max_freq

    def __repr__(self):
        return self.name
    
    def __hash__(self) -> int:
        return hash((self.name, self.content))
    
    def __eq__(self, other: 'Document') -> bool:
        if not isinstance(other, Document):
            return NotImplemented
        return self.name.lower() == other.name.lower() and self.content.lower() == other.content.lower()