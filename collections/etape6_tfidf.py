def compute_tfidf(tf, idf):
    tfidf = {}
    for term in tf:
        tfidf[term] = tf[term] * idf.get(term, 0)
    return tfidf

if __name__ == "__main__":
    tf = {"data":0.6,"mining":0.4}
    idf = {"data":0.0,"mining":0.69}
    print(compute_tfidf(tf, idf))
