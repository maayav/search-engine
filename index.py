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
    # Collect all 0-based positions for each term in this single document
    positions = {}
    for pos, term in enumerate(terms):
        positions.setdefault(term, []).append(pos)

    # Wrap each term's positions with doc_id in the tutorial's posting format
    return {term: [doc_id, pos_list] for term, pos_list in positions.items()}


def merge(main_index, page_index):
    # Append this document's [doc_id, [positions]] posting to each term's global list
    for term, posting in page_index.items():
        main_index.setdefault(term, []).append(posting)

if __name__ == "__main__":
    toy = {1: "web retrieval web search information",
           2: "search engine web ranking",
           3: "web search course information search"}
    main = {}
    for doc_id, text in toy.items():
        merge(main, build_page_index(doc_id, normalize(text, stem=False)))
    for term in ["web", "search", "information", "engine", "ranking", "course"]:
        print(term, main.get(term))