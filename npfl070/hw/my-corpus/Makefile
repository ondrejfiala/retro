# Makefile for corpus scraping and frequency analysis

all: install corpus freq
	@type freq

install:
	python -m pip install -r requirements.txt

corpus:
	python scrape_corpus.py download

freq:
	python scrape_corpus.py analyze

clean:
	rm -f corpus.txt freq.txt

