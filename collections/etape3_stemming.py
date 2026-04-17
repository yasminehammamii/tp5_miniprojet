from nltk.stem import PorterStemmer

stemmer = PorterStemmer()

def stem_words(words):
    return [stemmer.stem(w) for w in words]

if __name__ == "__main__":
    words = ["running","runs","played"]
    print(stem_words(words))
