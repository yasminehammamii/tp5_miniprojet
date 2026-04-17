import math

def compute_idf(documents):
    idf = {}
    N = len(documents)
    terms = set(term for doc in documents.values() for term in doc)
    for term in terms:
        df = sum(1 for doc in documents.values() if term in doc)
        idf[term] = math.log(N / df)
    return idf

if __name__ == "__main__":
    docs = {
        "d1": ["data","mining"],
        "d2": ["data","analysis"]
    }
    print(compute_idf(docs))
