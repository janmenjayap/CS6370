import sys
import json
from vocabulary import *
from bigramCorrection import *
from editDistance import *

if __name__ == "__main__":
    # Load the Crane Field dataset from the JSON file
    with open('../cranfield/cran_docs.json', 'r', encoding='utf-8') as file:
        cran_dataset = json.load(file)

    # Redirect stdout to capture print statements
    original_stdout = sys.stdout
    sys.stdout = open('output.txt', 'w')

    vocabulary = construct_vocabulary(corpus=cran_dataset)
    if vocabulary is not None:
        print(f"The vocalbulary has been created successfully.\nIt consists of {len(vocabulary)} # of types.\n")
    else:
        print("Error in input format. Please check the provided documents.")

    typos = ['boundery', 'transiant', 'aerplain']
    typo_top_candidates = []

    # Create an instance of the BigramCorrection class
    bigram_corrector = BigramCorrection(vocabulary)

    # Find and print top candidates for each typo using bigrams
    print(f"Typos: [(Top-Candidate, overlapped bigrams)]")
    for typo in typos:
        top_candidates_bigram = bigram_corrector.find_top_candidates(typo)
        print(f"'{typo}': {top_candidates_bigram}")
        top_candidates = [elements[0] for elements in top_candidates_bigram]
        typo_top_candidates.append([typo, top_candidates])

    # Create an instance of EditDistanceCalculator with equal costs of 1
    edit_distance_equal_cost = EditDistanceCalculator(deletion_cost=1, insertion_cost=1, substitution_cost=1)
    # Find and print top candidates for each typo using equal-cost edit distance measure
    print(f"\nCosts: [(deletion, 1), (insertion, 1), (substitution, 1)]")
    print(f"Typos: [(Top-Candidate, equal-cost edit-distance measure)]")
    for element in typo_top_candidates:
        typo = element[0]
        candidates = element[1]

        top_candidates_distance_equal = edit_distance_equal_cost.find_distances_to_candidates(typo, candidates)
        print(f"'{typo}': {top_candidates_distance_equal}")

    # Create an instance of EditDistanceCalculator with equal costs
    edit_distance_nonequal_cost = EditDistanceCalculator(deletion_cost=3, insertion_cost=3, substitution_cost=4)
    # Find and print top candidates for each typo using equal-cost edit distance measure
    print(f"\nCosts: [(deletion, 3), (insertion, 3), (substitution, 4)]")
    print(f"Typos: [(Top-Candidate, nonequal-cost edit-distance measure)]")
    for element  in typo_top_candidates:
        typo = element[0]
        candidates = element[1]

        top_candidates_distance_nonequal = edit_distance_nonequal_cost.find_distances_to_candidates(typo, candidates)
        print(f"'{typo}': {top_candidates_distance_nonequal}")

    # Create an instance of EditDistanceCalculator with equal costs
    edit_distance_nonequal_cost = EditDistanceCalculator(deletion_cost=5, insertion_cost=5, substitution_cost=1)
    # Find and print top candidates for each typo using equal-cost edit distance measure
    print(f"\nCosts: [(deletion, 5), (insertion, 5), (substitution, 1)]")
    print(f"Typos: [(Top-Candidate, nonequal-cost edit-distance measure)]")
    for element  in typo_top_candidates:
        typo = element[0]
        candidates = element[1]

        top_candidates_distance_nonequal = edit_distance_nonequal_cost.find_distances_to_candidates(typo, candidates)
        print(f"'{typo}': {top_candidates_distance_nonequal}")

    # Create an instance of EditDistanceCalculator with equal costs
    edit_distance_nonequal_cost = EditDistanceCalculator(deletion_cost=1, insertion_cost=1, substitution_cost=5)
    # Find and print top candidates for each typo using equal-cost edit distance measure
    print(f"\nCosts: [(deletion, 1), (insertion, 1), (substitution, 5)]")
    print(f"Typos: [(Top-Candidate, nonequal-cost edit-distance measure)]")
    for element  in typo_top_candidates:
        typo = element[0]
        candidates = element[1]

        top_candidates_distance_nonequal = edit_distance_nonequal_cost.find_distances_to_candidates(typo, candidates)
        print(f"'{typo}': {top_candidates_distance_nonequal}")

