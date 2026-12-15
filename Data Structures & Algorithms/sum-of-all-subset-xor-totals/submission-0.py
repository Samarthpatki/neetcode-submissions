class Solution:
    def subsetXORSum(self, nums: List[int]) -> int:

        def dfs(i : int , current_xor:int)-> int:
            #base case 
            if i == len(nums):
                return current_xor
            
            #includecase
            include = dfs(i+1 , current_xor ^ nums[i])
            
            # skip case 
            skip = dfs(i+1 , current_xor)

            return include + skip 
        return dfs(0,0)


        