import sys
from wordSimilarity import *

# Usage of the class for the Wordnet problem
word_similarity_calculator = WordSimilarityCalculator('advance', 'progress')

# Redirect stdout to capture print statements
original_stdout = sys.stdout
sys.stdout = open('output.txt', 'w')

# Task 1: Print synsets
word_similarity_calculator.print_synsets()
print()

# Task 2: Print definitions
word_similarity_calculator.print_definitions()
print()

# Task 3: Calculate similarity
word_similarity_calculator.calculate_similarity()
print()
