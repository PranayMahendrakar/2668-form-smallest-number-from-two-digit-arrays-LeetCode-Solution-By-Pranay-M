class Solution:
    def minNumber(self, nums1: List[int], nums2: List[int]) -> int:
        # Check for common digit
        common = set(nums1) & set(nums2)
        if common:
            return min(common)
        
        # No common digit, form smallest two-digit number
        min1 = min(nums1)
        min2 = min(nums2)
        
        # Form the smallest number with these two digits
        if min1 < min2:
            return min1 * 10 + min2
        else:
            return min2 * 10 + min1