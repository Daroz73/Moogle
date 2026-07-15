from Engine.document import Document
import math


class Library:
    def __init__(self, rutes:list[str]):
        self.documents: list[Document] = []
        self._n_i:dict[str, int] = {} # number of documents where is t:str
        self.idfs:dict[str, float] = {}
        self.doc_vectors:dict[Document, dict[str, float]] = {} # vector weight of each t_i
        if len(rutes) > 0:
            for rute in rutes:
                self.documents.append(Document(rute))
            self._term_doc_freq()
            self._idf()
            self._create_doc_vectors()
        else:
            print("No hay documentos para gargar")

    def _term_doc_freq(self) -> None:
        if len(self.documents) > 0:
            for doc in self.documents:
                if doc.loaded:
                    for t in doc.words.keys():
                        if not t in self._n_i.keys():
                            self._n_i[t] = 1
                        else:
                            self._n_i[t] += 1

    def _idf(self) -> None:
        n = len(self.documents) if len(self.documents) > 0 else 1
        for t in self._n_i.keys():
            self.idfs[t] = math.log10(n / self._n_i[t])

    def _create_doc_vectors(self) -> None:
        if len(self.documents) > 0 and len(self.idfs.keys()) > 0:
            for d in self.documents:
                for t in d.words.keys():
                    if not d in self.doc_vectors.keys():
                        self.doc_vectors[d] = {t: self.idfs[t] * d.tf[t] if t in d.tf.keys() else 0}
                    else:
                        self.doc_vectors[d][t] = self.idfs[t] * d.tf[t] if t in d.tf.keys() else 0