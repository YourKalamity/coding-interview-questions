# A pangram is a string where each letter in the alphabet
# appears at least once.
# The function should take a `str` sentence and return 
# True if the sentence is a pangram else False

class Solution:
    def check_is_pangram(self, sentence: str) -> bool:
        alphabet = "abcdefghijklmnopqrstuvwxyz"
        seen_characters = set()

        for character in sentence:
            if character in alphabet:
                seen_characters.add(character)
                if len(seen_characters) == len(alphabet):
                    return True
        return False
