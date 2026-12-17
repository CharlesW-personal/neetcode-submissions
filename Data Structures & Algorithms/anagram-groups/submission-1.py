class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        
        anagram_groups = defaultdict(list)

        for i in strs:
            
            letter_count = [0] * 26

            for j in i:
                letter_count[ord(j) - ord("a")] += 1
            
            anagram_groups[tuple(letter_count)].append(i)

        return list(anagram_groups.values())



