class EditDistanceCalculator:

    def __init__(self, deletion_cost=None, insertion_cost=None, substitution_cost=None):
        """
        Initialize the EditDistanceCalculator.

        Parameters:
        - equal_costs (bool): If True, use equal costs for deletion, insertion, and substitution.
        - cost_deletion (list): Cost matrix for deletion.
        - cost_insertion (list): Cost matrix for insertion.
        - cost_substitution (list): Cost matrix for substitution.
        """
        self.deletion_cost = deletion_cost
        self.insertion_cost = insertion_cost
        self.substitution_cost = substitution_cost

    def edit_distance(self, s1, s2):
        """
        Compute the Edit Distance between two strings.

        Parameters:
        - s1 (str): The first input string.
        - s2 (str): The second input string.

        Returns:
        - int: The Edit Distance between the two strings.
        """
        m, n = len(s1), len(s2)

        # Initialize a matrix to store the distances
        dp = [[0] * (n + 1) for _ in range(m + 1)]

        # Fill in the matrix
        for i in range(m + 1):
            for j in range(n + 1):
                if i == 0:
                    dp[i][j] = j*self.deletion_cost
                elif j == 0:
                    dp[i][j] = i*self.insertion_cost
                elif s1[i - 1] == s2[j - 1]:
                    dp[i][j] = dp[i - 1][j - 1]
                else:
                    dp[i][j] = min(dp[i - 1][j] + self.deletion_cost,        # Deletion
                                   dp[i][j - 1] + self.insertion_cost,        # Insertion
                                   dp[i - 1][j - 1] + self.substitution_cost)  # Substitution

        return dp[m][n]

    def find_distances_to_candidates(self, typo, candidates):
        """
        Find the candidate among a list of candidates closest to the typo using Edit Distance.

        Parameters:
        - typo (str): The typo for which the closest candidate is sought.
        - candidates (list): List of candidate strings.

        Returns:
        - str: The closest candidate to the typo.
        """
        # print('candidates:', candidates)
        distances = [(candidate, self.edit_distance(typo, candidate)) for candidate in candidates]
        sorted_distances = sorted(distances, key=lambda x: x[1])  # Sort by distance

        return sorted_distances