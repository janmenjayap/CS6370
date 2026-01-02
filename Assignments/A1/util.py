'''Add your import statements here
'''
import sys
import json
import nltk
import string
from nltk.tokenize import word_tokenize
from sklearn.feature_extraction.text import TfidfVectorizer

nltk.download('punkt')
nltk.download('stopwords')
nltk.download('wordnet')

'''Add any utility functions here
'''

def create_custom_stopwords(corpus, min_tfidf=0.03):
    """
    Create a custom list of stopwords based on TF-IDF scores.

    Parameters:
    - corpus (list): A list of text documents.
    - max_fraction (float): Maximum fraction of types to consider with high TF-IDF scores.
    - min_tfidf (float): Minimum TF-IDF score to consider a term significant.

    Returns:
    - list: A list of custom stopwords.
    """

    try:
        # Extract text content from the 'body' field of each document
        corpus = [doc['body'] for doc in corpus]

        # Use TfidfVectorizer to calculate TF-IDF scores
        tfidf_vectorizer = TfidfVectorizer(tokenizer=word_tokenize)
        tfidf_matrix = tfidf_vectorizer.fit_transform(corpus)

        # Get feature names (terms)
        feature_names = tfidf_vectorizer.get_feature_names_out()

        # Calculate mean TF-IDF score for each term across all documents
        avg_tfidf_scores = tfidf_matrix.mean(axis=0).A1

        # Sort terms by average TF-IDF score in descending order
        sorted_terms = [term for term in sorted(zip(feature_names, avg_tfidf_scores), key=lambda x: x[1], reverse=True)]

        # Take the top 'num_types' terms with TF-IDF score above 'min_tfidf'
        high_tfidf_terms = [term for term, score in sorted_terms[:len(sorted_terms)] if score > min_tfidf]

        # Manually inspect and add domain-specific stopwords
        custom_stopwords = []

        # Create the final custom stopwords list
        custom_stopwords += high_tfidf_terms

        return custom_stopwords

    except (TypeError, KeyError) as error:
        # Handle errors related to incorrect input format
        print(f"Error: {error}")
        return None

