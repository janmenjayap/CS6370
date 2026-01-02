import string
from nltk.metrics import BigramAssocMeasures

class BigramCorrection:

    def __init__(self, vocabulary):
        """
        Initialize the BigramCorrection class.

        Parameters:
        - vocabulary (set): Set of unique non-alphanumeric tokens.
        """
        self.vocabulary = vocabulary
        self.bigrams = self._generate_bigrams()

    def _generate_bigrams(self):
        """
        Generate a list of all possible bigrams of the English alphabet (both uppercase and lowercase).

        Returns:
        - list: List of all possible bigrams.
        """
        alphabet = string.ascii_lowercase
        bigrams = [a + b for a in alphabet for b in alphabet]
        bigrams += [a + b for a in alphabet.upper() for b in alphabet.upper()]
        return bigrams

    def calculate_bigram_vector(self, word):
        """
        Calculate the binary bigram vector for a given word.

        Parameters:
        - word (str): The word for which the bigram vector is calculated.

        Returns:
        - list: Binary bigram vector for the given word.
        """
        return [1 if bigram in word else 0 for bigram in self.bigrams]

    def calculate_overlap(self, vector1, vector2):
        """
        Calculate the overlap between two binary vectors.

        Parameters:
        - vector1 (list): Binary vector.
        - vector2 (list): Binary vector.

        Returns:
        - int: Number of overlapping elements.
        """
        return sum(v1 * v2 for v1, v2 in zip(vector1, vector2))

    def find_top_candidates(self, typo, top_n=5):
        """
        Find the top candidate corrections for a given typo.

        Parameters:
        - typo (str): The typo for which candidates are sought.
        - top_n (int): Number of top candidates to return.

        Returns:
        - list: Top candidate corrections for the given typo.
        """
        typo_vector = self.calculate_bigram_vector(typo)

        def sorting_key(item):
            word, overlap_score = item
            alphabetical_score = word  # Alphabetical order as a tiebreaker
            return (overlap_score, alphabetical_score)

        overlap_scores = [(word, self.calculate_overlap(typo_vector, self.calculate_bigram_vector(word))) for word in self.vocabulary]
        ranked_candidates = sorted(overlap_scores, key=sorting_key, reverse=True)[:top_n]
        return ranked_candidates

