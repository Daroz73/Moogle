import re

PREPOSITIONS = {'a', 'ante', 'hasta', 'de', 'desde', 'con', 
                'contra', 'bajo', 'cabe', 'en', 'entre',
                'hacia', 'para', 'por', 'segun', 'sin', 'so',
                'sobre', 'tras'}

ARTICULES = {'la', 'lo', 'las', 'los'}

CONJUNTIONS = {'u', 'e', 'y', 'o'}

OTHERS = {'\n', '/', '\t', '@', '\r', '\a', '\f', '\v', '\b', '?', '(', ')', '[', ']', '!'}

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
                self._count_worlds(self._div_in_words(self.content))
                self.name = doc.name[doc.name.rfind("\\") + 1 : doc.name.rfind(".")]
                self.max_freq = max(self.words.values())
                self._TF()
        except:
            print("No se pudo cargar el archivo")

    def _count_worlds(self, doc:list[str]) -> None:
        if doc:
            for w in doc:
                if not (w.lower() in PREPOSITIONS and w.lower() in ARTICULES and w.lower() in CONJUNTIONS and w.lower() in OTHERS):
                    if w.lower() not in self.words.keys():
                        self.words[w.lower()] = 1
                    else:
                        self.words[w.lower()] += 1
    
    def _TF(self) -> None:
        for k in self.words:
            self.tf[k] = self.words[k] / self.max_freq

    def _div_in_words(self, text:str) -> list[str]:
        if not text:
            return []
        words = re.findall(r'\b[\wáéíóúñÁÉÍÓÚÑ]+\b', text)
        return words

    def __repr__(self):
        return self.content