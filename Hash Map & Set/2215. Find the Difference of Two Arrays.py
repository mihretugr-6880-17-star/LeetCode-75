class Solution:
    def findDifference(self, nums1: list[int], nums2: list[int]) -> list[list[int]]:
        if not nums1 and not nums2:
            return [[], []]
        
        if not nums1:
            return [[], list(set(nums2))]

        if not nums2:
            return [list(set(nums1)), []]

        set1 = set(nums1)
        set2 = set(nums2)

        only_in_nums1 = []
        only_in_nums2 = []

        for i in set1:
            if i not in set2:
                only_in_nums1.append(i)

        for i in set2:
            if i not in set1:
                only_in_nums2.append(i)

        return [only_in_nums1, only_in_nums2]