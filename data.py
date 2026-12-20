import json
import os
import urllib.request
import zipfile

# BEIR SciFact archive (5,183 docs, 300 test queries, 339 positive test judgments)
URL = "https://public.ukp.informatik.tu-darmstadt.de/thakur/BEIR/datasets/scifact.zip"


def download(folder="data"):
    # Download and extract once; reuse the local directory on later runs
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

    # Combine title + abstract per document to mirror the tutorial's page text
    corpus = {}
    with open(os.path.join(path, "corpus.jsonl"), encoding="utf-8") as f:
        for line in f:
            d = json.loads(line)
            corpus[d["_id"]] = d["title"] + " " + d["text"]

    # Keep only positive relevance judgments from the test split (skip header)
    qrels = {}  # query id -> {doc id: relevance}
    with open(os.path.join(path, "qrels", "test.tsv"), encoding="utf-8") as f:
        next(f)
        for line in f:
            qid, did, score = line.rstrip("\n").split("\t")
            if int(score) > 0:
                qrels.setdefault(qid, {})[did] = int(score)

    # Filter queries.jsonl down to test queries that appear in qrels
    queries = {}
    with open(os.path.join(path, "queries.jsonl"), encoding="utf-8") as f:
        for line in f:
            d = json.loads(line)
            if d["_id"] in qrels:
                queries[d["_id"]] = d["text"]

    return corpus, queries, qrels