class Solution:
    def search(self, nums: List[int], target: int) -> int:
        #Binary search : as the array is sorted , divide the array in middle , then check if the target is less than middle or greater than , if less than then move to the left side of the array, if greater than then move right side of the array. achieve in O(logn)
        # nums=[-1,0,2,4,6,8]
        low = 0
        high = len(nums) - 1
        while low <= high:
            mid = (low + high) // 2
            if nums[mid] == target:
                return mid
            if target < nums[mid]: 
                high = mid - 1
            else : 
                low = mid +  1 
        return -1
            


            
        