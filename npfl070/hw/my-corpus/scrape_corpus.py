import sys
import re
import requests
from collections import Counter

# Some funny books in German
GERMAN_URLS = [
    # Project Gutenberg - Psychologische Typen (Jung)
    "https://www.gutenberg.org/ebooks/61543.txt.utf-8",
    # Project Gutenberg - Faust (Goethe)
    "https://www.gutenberg.org/ebooks/2229.txt.utf-8",
    # Project Gutenberg - Die Wahlverwandtschaften (Goethe)
    "https://www.gutenberg.org/ebooks/2403.txt.utf-8",
    # Project Gutenberg - Massenpsychologie und Ich-Analyse (Freud)
    "https://www.gutenberg.org/ebooks/30843.txt.utf-8",
    # Project Gutenberg - Die Traumdeutung (Freud)
    "https://www.gutenberg.org/ebooks/40739.txt.utf-8",
    # Project Gutenberg - Das Unheimliche (Freud)
    "https://www.gutenberg.org/ebooks/34222.txt.utf-8",
    # Project Gutenberg - Also sprach Zarathustra (Nietzsche)
    "https://www.gutenberg.org/ebooks/7205.txt.utf-8",
    # Project Gutenberg - Die Verwandlung (Kafka)
    "https://www.gutenberg.org/ebooks/22367.txt.utf-8",
    # Project Gutenberg - Jenseits von Gut und Böse (Nietzsche)
    "https://www.gutenberg.org/ebooks/7204.txt.utf-8",
    # Project Gutenberg - Der Wille zur Macht (Nietzsche)
    "https://www.gutenberg.org/ebooks/60360.txt.utf-8",
    # Project Gutenberg - Massenpsychologie und Ich-Analyse (Nietzsche)
    "https://www.gutenberg.org/ebooks/30843.txt.utf-8",
    # Project Gutenberg - Jud Suss (Feuchtwanger)
    "https://www.gutenberg.org/ebooks/69944.txt.utf-8",
]

CORPUS_FILE = "corpus.txt"
FREQ_FILE = "freq.txt"


def download_corpus():
    with open(CORPUS_FILE, "w", encoding="utf-8") as out:
        for url in GERMAN_URLS:
            print(f"Download: {url}")
            try:
                r = requests.get(url, timeout=30)
                r.encoding = r.apparent_encoding or "utf-8"
                out.write(r.text)
            except Exception as e:
                print(f"Error during download {url}: {e}")
    print(f"Corpus saved into {CORPUS_FILE}")


def analyze_corpus(top_count: int = 50):
    with open(CORPUS_FILE, "r", encoding="utf-8") as f:
        text = f.read().lower()
    # really simple tokenization, keeping "ss" etc.
    tokens = re.findall(r"\b\w+\b", text, re.UNICODE)
    freq = Counter(tokens)
    most_common = freq.most_common(top_count)
    with open(FREQ_FILE, "w", encoding="utf-8") as out:
        for word, count in most_common:
            out.write(f"{word}\t{count}\n")
    print(f"50 most common tokens stored in {FREQ_FILE}")
    print(f"Total number of words in corpus: {len(tokens)}")


if __name__ == "__main__":
    if len(sys.argv) < 2:
        download_corpus()
        analyze_corpus()
    elif sys.argv[1] == "download":
        download_corpus()
    elif sys.argv[1] == "analyze":
        analyze_corpus()
