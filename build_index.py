import time
from data import load
from index import normalize, build_page_index, merge

corpus, queries, qrels = load()

main = {}
start = time.time()
for doc_id in list(corpus)[:100]:
    merge(main, build_page_index(doc_id, normalize(corpus[doc_id])))
print(f"{len(main)} unique terms in 100 documents, {time.time() - start:.2f} s")

for term in list(main)[:5]:
    print(term, main[term])

norm = {d: normalize(corpus[d]) for d in list(corpus)[:100]}
print(corpus["4983"][:150])
print(norm["4983"][:8])

for term, postings in main.items():
    for doc_id, positions in postings:
        assert all(norm[doc_id][p] == term for p in positions)
print("all positions verified")