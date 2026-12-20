from data import load 
corpus,queries , qrels = load()
print(len(corpus), len(queries) , sum(len(v) for v in qrels.values()))

