DOCUMENT SIMILARITY CORE ENGINE

How to run:
1. Open a terminal in the project folder.
2. Go to the src folder:
   cd src
3. Run the program:
   python main.py

Optional:
You can also pass a custom folder path containing .txt files:
   python main.py ../data

Project structure:
- src/hash_table.py         -> custom hash table with chaining
- src/document_reader.py    -> reads .txt files from a folder
- src/preprocessing.py      -> lowercase, punctuation removal, tokenization, shingles
- src/indexing.py           -> builds document representations using the custom hash table
- src/similarity.py         -> pairwise Jaccard similarity
- src/sorting.py            -> custom merge sort for ranking results
- src/display.py            -> terminal output formatting
- src/main.py               -> main program entry point
- data/                     -> test dataset

Notes:
- The program uses 2-word shingles.
- The hash table stores shingle frequencies.
- Similarity is computed using Jaccard similarity on unique shingles.
