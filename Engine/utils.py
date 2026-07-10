from dataclasses import dataclass
import re


PREPOSITIONS = {'a', 'ante', 'hasta', 'de', 'desde', 'con', 
                'contra', 'bajo', 'cabe', 'en', 'entre',
                'hacia', 'para', 'por', 'segun', 'sin', 'so',
                'sobre', 'tras'}

ARTICULES = {'la', 'lo', 'las', 'los'}

CONJUNTIONS = {'u', 'e', 'y', 'o'}

OTHERS = {'\n', '/', '\t', '@', '\r', '\a', '\f', '\v', '\b', '?', '(', ')', '[', ']', '!'}


@dataclass
class Utils:
    @staticmethod
    def div_in_words(text:str) -> list[str]:
        if not text:
            return []
        words = re.findall(r'\b[\wáéíóúñÁÉÍÓÚÑ]+\b', text)
        filter_words = []
        for w in words:
            if w in PREPOSITIONS or w in ARTICULES or w in CONJUNTIONS or w in OTHERS:
                continue
            else:
                filter_words.append(w)
        return filter_words
    
    @staticmethod
    def count_words(items:list[str]) -> dict[str, int]:
        result:dict[str, int] = {}
        if items:
            for i in items:
                if i in result.keys():
                    result[i] += 1
                else:
                    result[i] = 1
        return result