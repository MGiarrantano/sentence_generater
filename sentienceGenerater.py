"""
porgram: sentenceGenerater.py
3/4/2026
Chapter 5 Case Study (pages 129 - 132)


"""

import random

# Global variables containing the tuple lists with different parts of speech that ALL our functions can use
articles = ("A", "THE")

nouns = ("BOY", "GIRL", "BAT", "BALL", "DOG", "CAT", "TURTLE", "PIZZA", "NEW YORK", "LAPTOP", "UNCLE", "CAR", "TABLE")

verbs = ("HIT", "SAW", "LIKED", "JUMPED", "ATE", "FELL", "SNEEZED", "RAN", "SLAPPED")

prepositions = ("WITH", "BY", "ABOVE", "BETWEEN", "AROUND", "IN", "FOR")

# Definition of the sentence() function
def sentence():
	"""Builds and returns a sentence"""
	return nounPhrase() + " " + verbPhrase()

# Denfinition of the nounPhase() function
def nounPhrase():
	"""Builds and returns a noun phrase"""
	return random.choice(articles) + " " + random.choice(nouns)

# Definition of the verbPhrase() function
def verbPhrase():
	"""Builds and returns a verb phrase"""
	return random.choice(verbs) + " " + nounPhrase() + " " + prepositionalPhrase()

# Definition of the prepositionalPhrase() function
def prepositionalPhrase():
	"""Builds and returns a prepositional phrase"""
	return random.choice(prepositions) + " " + nounPhrase()

# Definition of the main() function
def main():
	# Prompt the user for the number of sentences to generate
	number = int(input("Please, enter the number of sentences you'd like to see: "))
	# FOR loop to repeat calling the sentence() function
	for count in range(number):
		print(sentence())
	input("\nSentences compete. Press ENTER to exit")

# Global call to main() for program execution
if __name__ == '__main__':
	main()