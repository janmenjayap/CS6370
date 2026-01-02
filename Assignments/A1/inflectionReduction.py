from util import *

# Add your import statements here
from nltk.stem import PorterStemmer

class InflectionReduction:

	def reduce(self, text):
		"""
		Stemming/Lemmatization

		Parameters
		----------
		text : list
			A list of lists where each sub-list is a sequence of tokens
			representing a sentence

		Returns
		-------
		list
			A list of lists where each sub-list is a sequence of
			stemmed/lemmatized tokens representing a sentence
		"""

		try:
			# Check if the input is a list
			if not isinstance(text, list):
				raise ValueError("Input 'text' must be a list")

			# Check if each element in the list is also a list
			if not all(isinstance(sentence, list) for sentence in text):
				raise ValueError("Each element in 'text' must be a list of list of token")

			# Initialize PorterStemmer
			porter_stemmer = PorterStemmer()

			# Initialize the result list
			reducedText = []

			# Perform stemming/lemmatization on each sentence
			for sentence_tokens in text:
				# Check if each element in the sub-list is a string
				if not all(isinstance(token, str) for token in sentence_tokens):
					raise ValueError("Each token in a sentence must be a string")

				# Apply stemming/lemmatization to each token in the sentence
				stemmed_tokens = [porter_stemmer.stem(token) for token in sentence_tokens]

				# Add the stemmed/lemmatized tokens for the current sentence to the result
				reducedText.append(stemmed_tokens)

			return reducedText

		except Exception as error:
			print(f"Error: {error}")
			return None


