from util import *

# Add your import statements here
from nltk.tokenize import TreebankWordTokenizer

class Tokenization():

	def naive(self, text):
		"""
		Tokenization using a Naive Approach

		Parameters
		----------
		arg1 : list
			A list of strings where each string is a single sentence

		Returns
		-------
		list
			A list of lists where each sub-list is a sequence of tokens
		"""

		try:
			# Check if the input is a list
			if not isinstance(text, list):
				raise ValueError("Input 'text' must be a list")

			# Check if each element in the list is also a string
			if not all(isinstance(sentence, str) for sentence in text):
				raise ValueError("Each element in 'text' must be a string")

			tokenizedText = []  # Initialize the list to store tokenized sentences

			# Iterate through each sentence in the input text
			for sentence in text:
				# Step 1: Split by Whitespace
				tokens = sentence.split()

				# Step 2: Handle Punctuation
				tokens = [word.strip(".,!?()\"'") for word in tokens]

				# Step 3: Special Cases - Handle contractions
				tokens = [subword if "'" in subword else subword for word in tokens for subword in word.split("'")]

				# Step 4: Remove empty strings
				tokens = list(filter(None, tokens))

				# Append the tokenized sentence to the result list
				tokenizedText.append(tokens)

			return tokenizedText

		except Exception as error:
			print(f"Error: {error}")
			return None

	def pennTreeBank(self, text):
		"""
		Tokenization using the Penn Tree Bank Tokenizer

		Parameters
		----------
		arg1 : list
			A list of strings where each string is a single sentence

		Returns
		-------
		list
			A list of lists where each sub-list is a sequence of tokens
		"""

		try:
			# Check if the input is a list
			if not isinstance(text, list):
				raise ValueError("Input 'text' must be a list")

			# Check if each element in the list is also a string
			if not all(isinstance(sentence, str) for sentence in text):
				raise ValueError("Each element in 'text' must be a string")

			# Initialize an empty list to store the tokenized sentences
			tokenizedText = []

			# Instantiate the Penn Treebank Word Tokenizer
			tokenizer = TreebankWordTokenizer()

			# Iterate through each sentence in the input text
			for sentence in text:
				# Step 1: Word Tokenization using Penn Treebank Tokenizer
				tokens = tokenizer.tokenize(sentence)

				# Append the tokenized sentence to the result list
				tokenizedText.append(tokens)

			# Return the final tokenized result
			return tokenizedText

		except Exception as error:
			print(f"Error: {error}")
			return None