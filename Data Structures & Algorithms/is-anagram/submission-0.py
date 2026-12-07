class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        list1 = {}
        list2 = {}
        for i in s:
            if i in list1:
                list1[i] += 1
            else:
                list1[i] = 1
        for i in t:
            if i in list2:
                list2[i] += 1
            else:
                list2[i] = 1

        if list1 == list2:
            return True
        else:
            return False