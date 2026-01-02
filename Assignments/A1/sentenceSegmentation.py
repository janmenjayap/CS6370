from util import *

# Add your import statements here
from nltk.tokenize import PunktSentenceTokenizer

class SentenceSegmentation():

	def naive(self, text):
		"""
		Sentence Segmentation using a Naive Approach

		Parameters
		----------
		arg1 : str
			A string (a bunch of sentences)

		Returns
		-------
		list
			A list of strings where each string is a single sentence
		"""

		try:
			# Check if the input is a string
			if not isinstance(text, str):
				raise ValueError("Input 'text' must be a string")

			# Initialize an empty list to store the splitted sentences.
			splitted_sentences = []

			# Set the first sentence as the current sentence.
			current_sentence = ""

			# Iterate through each character in the input text.
			for character in text:
				current_sentence += character

				# Check if the current character is a sentence-ending punctuation mark.
				if character in ['.', '?', '!']:
					# If yes, append the current sentence to the list of sentences and reset the current sentence.
					splitted_sentences.append(current_sentence)
					current_sentence = ""

			# Initialize an empty list to store the merged sentences.
			merged_sentences = []

			# Set the first sentence as the current sentence.
			current_sentence = splitted_sentences[0]

			# Iterate over the remaining sentences.
			for next_sentence in splitted_sentences[1:]:
				# Abbreviations, Decimal Numbers, and Ellipses
				if current_sentence.endswith('.') and (
				(current_sentence[-2].isdigit() and next_sentence[0].isdigit()) or
				(current_sentence[-2].isalpha() and next_sentence[0].isalpha()) or
				(next_sentence[0] == '.')):

					# Merge the sentences.
					current_sentence += next_sentence

				else:
					# Start a new sentence.
					merged_sentences.append(current_sentence)
					current_sentence = next_sentence

			# Append the last sentence.
			merged_sentences.append(current_sentence)

			# Assign the merged sentences to the variable 'segmentedText'.
			segmentedText = merged_sentences

			# Return the final list of segmented sentences.
			return segmentedText

		except Exception as error:
			print(f"Error: {error}")
			return None


	def punkt(self, text):
		"""
		Sentence Segmentation using the Punkt Tokenizer

		Parameters
		----------
		arg1 : str
			A string (a bunch of sentences)

		Returns
		-------
		list
			A list of strings where each strin is a single sentence
		"""

		try:
			# Check if the input is a string
			if not isinstance(text, str):
				raise ValueError("Input 'text' must be a string")

			# Create an instance of the PunktSentenceTokenizer
			tokenizer = PunktSentenceTokenizer()

			# Use the Punkt tokenizer to segment the input text into sentences
			segmentedText = tokenizer.tokenize(text)

			# Return the segmented sentences as a list of strings
			return segmentedText

		except Exception as error:
			print(f"Error: {error}")
			return None