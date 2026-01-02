import nltk
nltk.download('wordnet')

from nltk.corpus import wordnet

class WordSimilarityCalculator:
    """
    WordSimilarityCalculator class calculates path-based similarity
    between two words using WordNet synsets.
    """

    def __init__(self, word1=None, word2=None):
        # Constructor to initialize the class with two words
        self.word1 = word1
        self.word2 = word2

    def _get_synsets(self, word):
        # Method to retrieve synsets for a given word using WordNet
        return wordnet.synsets(word)

    def print_synsets(self):
        # Method to print synsets for each word to console and file
        print(f"Synsets for '{self.word1}':")
        synsets_word1 = self._get_synsets(self.word1)

        for synset in synsets_word1:
            print(f"- {synset.name()}: {synset.definition()}")
        print()

        print(f"Synsets for '{self.word2}':")
        synsets_word2 = self._get_synsets(self.word2)

        for synset in synsets_word2:
            print(f"- {synset.name()}: {synset.definition()}")
        print()

    def print_definitions(self):
        # Method to print definitions for a list of synsets
        print(f"Definitions for '{self.word1}':")
        synsets_word1 = self._get_synsets(self.word1)

        for synset in synsets_word1:
            print(f"- {synset.definition()}")
        print()

        print(f"Definitions for '{self.word2}':")
        synsets_word2 = self._get_synsets(self.word2)

        for synset in synsets_word2:
            print(f"- {synset.definition()}")
        print()

    def calculate_similarity(self):
        # Method to calculate path-based similarity between the synsets of two words
        synsets_word1 = self._get_synsets(self.word1)
        synsets_word2 = self._get_synsets(self.word2)

        # List to store similarity scores
        similarity_scores = []

        # Number of synsets for 'advance' and 'progress'
        m = len(synsets_word1)
        n = len(synsets_word2)

        # Print the number of calls to path_similarity
        print(f"Number of synsets of '{self.word1}': {m}")
        print(f"Number of synsets of '{self.word2}': {n}")
        print(f"Number of calls to path_similarity: {m * n}")

        # Nested loops to iterate through synsets of both words and calculate similarity
        for synset_word1 in synsets_word1:
            for synset_word2 in synsets_word2:
                # Calculate path similarity between synsets using the path_similarity method
                path_similarity = synset_word1.path_similarity(synset_word2)
                similarity_scores.append(path_similarity)

        # Remove None values (when there's no path between synsets)
        similarity_scores = [score for score in similarity_scores if score is not None]

        # Print the average similarity score
        if similarity_scores:
            average_similarity = sum(similarity_scores) / len(similarity_scores)
            print(f"Path-based similarity between '{self.word1}' and '{self.word2}': {average_similarity}")
        else:
            print(f"No path-based similarity found between '{self.word1}' and '{self.word2}'.")
