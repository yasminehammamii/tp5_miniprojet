STOPWORDS = {
    "a","an","and","are","as","at","be","by","for","from",
    "has","he","in","is","it","of","on","that","the","to"
}

def remove_stopwords(words):
    return [w for w in words if w not in STOPWORDS]

if __name__ == "__main__":
    words = ["this","is","a","simple","test"]
    print(remove_stopwords(words))
