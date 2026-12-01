class Solution:
    def groupAnagrams(self, strs: list[str]) -> list[list[str]]:
        seen = {}
        for word in strs :
            letters = tuple(sorted(word))
            if letters in seen:
                seen[letters].append(word)
            else:
                seen[letters] = [word]
        return list(seen.values())
