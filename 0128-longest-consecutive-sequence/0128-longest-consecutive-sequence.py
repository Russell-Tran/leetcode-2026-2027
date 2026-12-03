class Solution:
    def longestConsecutive(self, nums: list[int]) -> int:
        number_line = set(nums)
        longest_count = 0
        for num in number_line:
            running_count = 0
            # no left neighbor allowed
            if num - 1 not in number_line:
                # iterating to the right 
                while num + running_count in number_line:
                    running_count += 1
                longest_count = max(running_count, longest_count)

        return longest_count

"""
ANKI: the edge case is when nums is very large and so you could have many duplicate "origin" numbers 
and you would end up traversing your number line over and over again needlessly unless you iterated
over your number_line (set) rather than your nums (array)

"""