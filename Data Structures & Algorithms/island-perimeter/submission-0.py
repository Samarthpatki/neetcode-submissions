class Solution:
    def islandPerimeter(self, grid: List[List[int]]) -> int:
        rows , cols = len(grid) , len(grid[0])
        visited = set()

        def dfs(r:int, c:int) -> int :
            #Check out of bound or in water
            if r<0 or r>=rows or c<0 or c>=cols or grid[r][c]==0:
                return 1

            #check visited 
            if (r,c) in visited:
                return 0

            #insert in visited
            visited.add((r,c))

            #explore other directions
            perimeter = dfs(r+1, c) #down
            perimeter += dfs(r-1, c) #up
            perimeter += dfs(r,c+1) #right
            perimeter += dfs(r,c-1) #left

            return perimeter
        #find the first land and trigger dfs
        for r in range(rows):
            for c in range(cols):
                if grid[r][c]==1:
                    return dfs(r,c)
        return 0 
        