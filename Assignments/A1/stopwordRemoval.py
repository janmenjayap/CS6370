from util import *

# Add your import statements here
from nltk.corpus import stopwords

class StopwordRemoval():

	def customStopwordRemoval(self, text, stop_words):
		"""
		Stopword Removal using the a bottom-up approach w- a list of stopwords specific to the corpus

		Parameters
		----------
		arg1 : list
			A list of lists where each sub-list is a sequence of tokens
			representing a sentence

		Returns
		-------
		list
			A list of lists where each sub-list is a sequence of tokens
			representing a sentence with stopwords removed
		"""

		try:
			# Check if the input is a list
			if not isinstance(text, list):
				raise ValueError("Input 'text' must be a list")

			# Check if each element in the list is also a list
			if not all(isinstance(sentence, list) for sentence in text):
				raise ValueError("Each element in 'text' must be a list of tokens")

			# Initialize the result list
			stopwordRemovedText = []

			# Remove stopwords from each sentence
			for sentence_tokens in text:
				# Check if each element in the sub-list is a string
				if not all(isinstance(token, str) for token in sentence_tokens):
					raise ValueError("Each token in a sentence must be a string")

				# Use list comprehension to remove stopwords
				filtered_tokens = [token for token in sentence_tokens if token.lower() not in stop_words]
				stopwordRemovedText.append(filtered_tokens)

			return stopwordRemovedText

		except Exception as error:
			print(f"Error: {error}")
			return None

	def fromList(self, text):
		"""
		Sentence Segmentation using the Punkt Tokenizer

		Parameters
		----------
		arg1 : list
			A list of lists where each sub-list is a sequence of tokens
			representing a sentence

		Returns
		-------
		list
			A list of lists where each sub-list is a sequence of tokens
			representing a sentence with stopwords removed
		"""

		try:
			# Check if the input is a list
			if not isinstance(text, list):
				raise ValueError("Input 'text' must be a list")

			# Check if each element in the list is also a list
			if not all(isinstance(sentence, list) for sentence in text):
				raise ValueError("Each element in 'text' must be a list of tokens")

			# Get English stopwords
			stop_words = set(stopwords.words('english'))

			# Initialize the result list
			stopwordRemovedText = []

			# Remove stopwords from each sentence
			for sentence_tokens in text:
				# Check if each element in the sub-list is a string
				if not all(isinstance(token, str) for token in sentence_tokens):
					raise ValueError("Each token in a sentence must be a string")

				# Use list comprehension to remove stopwords
				filtered_tokens = [token for token in sentence_tokens if token.lower() not in stop_words]
				stopwordRemovedText.append(filtered_tokens)

			return stopwordRemovedText

		except Exception as error:
			print(f"Error: {error}")
			return None