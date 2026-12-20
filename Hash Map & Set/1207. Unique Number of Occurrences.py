class Solution:
    def uniqueOccurrences(self, arr: list[int]) -> bool:
        if len(arr) <= 1:
            return True

        count_appearance = {}
        for i in arr:
            if i in count_appearance:
                count_appearance[i] += 1
            else:
                count_appearance[i] = 1

        compare_count_appearance = set()

        for i in count_appearance.values():
            if i in compare_count_appearance:
                return False

            compare_count_appearance.add(i)

        return True