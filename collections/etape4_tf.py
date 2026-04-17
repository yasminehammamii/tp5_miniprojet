from collections import Counter

def compute_tf(words):
    tf = {}
    total = len(words)
    counts = Counter(words)
    for term in counts:
        tf[term] = counts[term] / total
    return tf

if __name__ == "__main__":
    words = ["data","data","mining"]
    print(compute_tf(words))
