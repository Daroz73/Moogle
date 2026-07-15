from Engine.library import Library
from Engine.document import Document
from Engine.query import Query



class Engine:
    def __init__(self, lib:Library, query:Query):
        self.lib = lib
        self.query = query
        self.query_vector:dict[str, float] = {}
        self._create_query_weight_vector()

    def _create_query_weight_vector(self) -> None:
        for q in self.query.terms.keys():
            if q in self.lib.idfs.keys():
                self.query_vector[q] = (self.query.a + (1.0 - self.query.a) * self.query.terms[q]/self.query.max_freq) * self.lib.idfs[q]
            else:
                self.query_vector[q] = 0

    def _scalar_prod(self, v_d:dict[str, float], q_v:dict[str, float]) -> float:
        if v_d is None or q_v is None:
            return 0
        result:float = 0
        for t_q in q_v.keys():
            if t_q in v_d.keys():
                result += v_d[t_q] * q_v[t_q]
        return result
    
    def _sim(self, v_d:dict[str, float], q_v:dict[str, float]) -> float:
        result:float = 0
        try:
            norm_d = self._scalar_prod(v_d, v_d) ** 0.5
            norm_q = self._scalar_prod(q_v, q_v) ** 0.5
            result = self._scalar_prod(v_d, q_v) / (norm_d * norm_q)
        except:
            print("No se puede realizar el calculo de similitud")
        return result
    
    def find_result(self) -> list[tuple[Document, float]]:
        result:list[tuple[Document, float]] = []
        if len(self.lib.documents) > 0 and len(self.query_vector.keys()) > 0:
            for i in range(len(self.lib.documents)):
                result.append((self.lib.documents[i], self._sim(self.lib.doc_vectors[self.lib.documents[i]], self.query_vector)))
        return self._merge_sort(result)
    
    def _merge_sort(self, items:list[tuple[Document, float]]) -> list[tuple[Document, float]]:
        if len(items) <= 1:
            return items
        mid = len(items) // 2
        left = self._merge_sort(items[:mid])
        right = self._merge_sort(items[mid:])
        return self._merge(items, left, right)
    
    def _merge(self, items:list[tuple[Document, float]], left:list[tuple[Document, float]],
               right:list[tuple[Document, float]]) -> list[tuple[Document, float]]:
        i = j = k = 0
        while i < len(left) and j < len(right):
            if left[i][1] >= right[j][1]:
                items[k] = left[i]
                i += 1
            else:
                items[k] = right[j]
                j += 1
            k += 1
        while i < len(left):
            items[k] = left[i]
            i += 1
            k += 1
        while j < len(right):
            items[k] = right[j]
            j += 1
            k += 1
        return items