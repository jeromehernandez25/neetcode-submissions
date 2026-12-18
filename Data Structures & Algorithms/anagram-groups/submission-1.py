class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        # Anagrams are identical once their characters are sorted,
        # so use the sorted letters as a dictionary key
        
        # groups maps sorted letter strings to groups with identical letters
        # defaultdict(list) creates an empty list the first time a key is used
        groups = defaultdict(list)

        for s in strs:
            # Get the key for this string by sorting its characters in a list,
            # and joining the characters with no spaces into a string
            key = "".join(sorted(s))
            # Add current string to its anagram group
            groups[key].append(s)
        
        # Each value is a group of anagrams, so return the groups as a list
        return list(groups.values())

                
