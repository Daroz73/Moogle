from Engine.utils import Utils

class Document:
    def __init__(self, rute:str) -> None:
        self.words:dict[str, int] = {}
        self.content:str = ""
        self.name:str = ""
        self.tf:dict[str, float] = {}
        self.max_freq:int = 0
        try:
            with open(rute, 'r', encoding='utf-8') as doc:
                self.content = doc.read()
                self.words = Utils.count_worlds(Utils.div_in_words(self.content))
                self.name = doc.name[doc.name.rfind("\\") + 1 : doc.name.rfind(".")]
                self.max_freq = max(self.words.values())
                self._TF()
        except:
            print("No se pudo cargar el archivo")
    
    def _TF(self) -> None:
        for k in self.words:
            self.tf[k] = self.words[k] / self.max_freq

    def __repr__(self):
        return self.content