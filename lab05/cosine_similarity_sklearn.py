"""
Rulare:
  pip install pandas scikit-learn
  python3 cosine_similarity_sklearn.py movies.csv
"""

import sys
import re

import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


HTML_TAG_RE = re.compile(r"<[^>]+>")


def clean_html(text):
    """Elimina tag-urile HTML din text."""
    return HTML_TAG_RE.sub(" ", str(text))


def main():
    path = sys.argv[1] if len(sys.argv) > 1 else "movies.csv"

    # --- 1. Citire dataset ---
    df = pd.read_csv(path)
    text_field = "overview"
    title_field = "title"

    if text_field not in df.columns:
        raise SystemExit(
            f"Campul '{text_field}' nu exista in CSV. "
            f"Campuri disponibile: {list(df.columns)}"
        )

    # pastram doar randurile cu text si curatam HTML
    df = df.dropna(subset=[text_field]).reset_index(drop=True)
    documents = df[text_field].apply(clean_html).tolist()
    titles = df[title_field].tolist() if title_field in df.columns \
        else [f"item {i}" for i in range(len(df))]

    print(f"Incarcate {len(documents)} filme din '{path}'.\n")

    # TF-IDF (TfidfVectorizer face lowercase + tokenizare + stopwords) ---
    tfidf = TfidfVectorizer(stop_words="english")
    response = tfidf.fit_transform(documents)

    print(f"Dimensiune vocabular (termeni unici): {len(tfidf.vocabulary_)}\n")

    # matricea de cosine similarity
    sim = cosine_similarity(response)
    print(f"Matricea de similaritate are forma: {sim.shape}\n")

    # pentru dataset-uri mari NU tiparim toata matricea
    # afisam doar un coltul din stanga-sus (primele N x N filme).
    N = min(10, len(titles))
    print("=" * 70)
    print(f"COSINE SIMILARITY - coltul {N}x{N} din matrice (rotunjit la 2 zecimale)")
    print("=" * 70)
    sim_df = pd.DataFrame(sim[:N, :N]).round(2)
    with pd.option_context("display.max_columns", None, "display.width", 200):
        print(sim_df)
    print()

    print(f"Legenda indici (primele {N}) -> titluri:")
    for i in range(N):
        print(f"  [{i:>2}] {titles[i]}")
    print()

    # cea mai asemanatoare pereche
    import numpy as np
    sim_no_diag = sim.copy()
    # ignoram similaritatea cu el insusi
    np.fill_diagonal(sim_no_diag, -1.0)
    i, j = np.unravel_index(np.argmax(sim_no_diag), sim_no_diag.shape)

    print("=" * 70)
    print("CEA MAI ASEMANATOARE PERECHE DE FILME")
    print("=" * 70)
    print(f"  '{titles[i]}'  <->  '{titles[j]}'")
    print(f"  Scor cosine similarity: {sim[i][j]:.4f}\n")

    # top 3 recomandari pentru primele filme
    sample = min(15, len(titles))
    print("=" * 70)
    print(f"TOP 3 FILME SIMILARE (exemplu, primele {sample} filme)")
    print("=" * 70)
    for i in range(sample):
        order = np.argsort(sim_no_diag[i])[::-1][:3]
        rec = ", ".join(f"{titles[j]} ({sim[i][j]:.2f})" for j in order)
        print(f"  {titles[i]}:\n     {rec}")


if __name__ == "__main__":
    main()
