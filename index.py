import re
from nltk.corpus import stopwords
from nltk.stem import PorterStemmer

STOP = set(stopwords.words("english"))
stemmer = PorterStemmer()

def normalize(text, stem=True):
    tokens = re.findall(r"[a-z0-9]+", text.lower())
    tokens = [t for t in tokens if t not in STOP]
    if stem:
        tokens = [stemmer.stem(t) for t in tokens]
    return tokens

def build_page_index(doc_id, terms):
    # TODO: return {term: [doc_id, [positions]]} for this one document.
    # Positions start at 0 and are counted after stop words are removed.
    ...

def merge(main_index, page_index):
    # TODO: for each term, append its [doc_id, [positions]] to main_index[term],
    # which is a list of such entries.
    ...

if __name__ == "__main__":
    toy = {1: "web retrieval web search information",
           2: "search engine web ranking",
           3: "web search course information search"}
    main = {}
    for doc_id, text in toy.items():
        merge(main, build_page_index(doc_id, normalize(text, stem=False)))
    for term in ["web", "search", "information", "engine", "ranking", "course"]:
        print(term, main.get(term))