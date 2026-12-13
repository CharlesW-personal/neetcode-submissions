from typing import List


class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        patterns_dict = {}

        for word in strs:
            str_hash = {}
            for index in range(len(word)):
                letter = word[index]
                str_hash[letter] = 1 + str_hash.get(letter, 0)

            sorted_hash = tuple(sorted(str_hash.items()))

            if sorted_hash not in patterns_dict:
                patterns_dict[sorted_hash] = []
            patterns_dict[sorted_hash].append(word)

        return list(patterns_dict.values())