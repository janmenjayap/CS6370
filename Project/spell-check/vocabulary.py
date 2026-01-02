import string
from nltk.tokenize import word_tokenize

def construct_vocabulary(corpus, keep_only_alpha_numeric=True):
    """
    Construct a vocabulary of unique tokens from a list of documents.

    Parameters:
    - documents (list): A list of dictionaries, each containing a 'body' field with text content.

    Returns:
    - set: A set containing unique tokens from the entire dataset.
    """

    # Combine text from all documents into a single string
    all_text = ' '.join([doc['body'] for doc in corpus])

    # Tokenize the combined text
    tokens = word_tokenize(all_text)

    # Remove puntuations
    tokens = [token.lower() for token in tokens if not all(char in string.punctuation for char in token)]

    if keep_only_alpha_numeric:
        tokens = [token.lower() for token in tokens if token.isalnum()]

    # Create a set to store unique tokens (vocabulary)
    vocabulary = set(tokens)

    return vocabulary