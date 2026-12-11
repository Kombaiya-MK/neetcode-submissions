class Solution:
    def findAnagrams(self, s: str, p: str) -> List[int]:
        hashMap = {}
        window = {}
        ans = []
        if len(p) > len(s):
            return []
        for i in p:
            hashMap[i] = hashMap.get(i, 0) + 1
        
        left = 0
        for right in range(len(s)):

            window[s[right]] = window.get(s[right], 0) + 1

            if right - left + 1 > len(p):
                window[s[left]] -= 1
                if window[s[left]] == 0:
                    del window[s[left]]
                left += 1
            
            if window == hashMap:
                ans.append(left)
            
        return ans

         