import json, os, urllib.request, zipfile

URL = "https://public.ukp.informatik.tu-darmstadt.de/thakur/BEIR/datasets/scifact.zip"

def download(folder="data"):
    os.makedirs(folder, exist_ok=True)
    path = os.path.join(folder, "scifact")
    if not os.path.exists(path):
        zip_path = os.path.join(folder, "scifact.zip")
        urllib.request.urlretrieve(URL, zip_path)
        with zipfile.ZipFile(zip_path) as z:
            z.extractall(folder)
    return path

def load(folder="data"):
    path = download(folder)
    corpus = {}
    with open(os.path.join(path, "corpus.jsonl"), encoding="utf-8") as f:
        for line in f:
            d = json.loads(line)
            corpus[d["_id"]] = d["title"] + " " + d["text"]

    qrels = {}                                   # query id -> {doc id: relevance}
    with open(os.path.join(path, "qrels", "test.tsv"), encoding="utf-8") as f:
        next(f)                                  # skip the header line
        for line in f:
            qid, did, score = line.rstrip("\n").split("\t")
            if int(score) > 0:
                qrels.setdefault(qid, {})[did] = int(score)

    queries = {}
    with open(os.path.join(path, "queries.jsonl"), encoding="utf-8") as f:
        for line in f:
            d = json.loads(line)
            if d["_id"] in qrels:                # keep only the test queries
                queries[d["_id"]] = d["text"]
    return corpus, queries, qrels