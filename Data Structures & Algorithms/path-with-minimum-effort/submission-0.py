class Solution:
    def minimumEffortPath(self, heights: List[List[int]]) -> int:
        rows, cols   = len(heights) , len(heights[0])

        #Min - heap that stores (current_max_effort, row , col)
        min_heap = [(0,0,0)]

        #keeps track of cells whose minimum efforts we have finalised. 
        visited = set()

        #Directions : down up left right 
        directions = [(1,0),(-1,0),(0, -1),(0,1)]

        while min_heap:

            effort,r,c = heapq.heappop(min_heap)

            #if we already this cell with a smaller/equal effort , skip it 
            if (r,c) in visited:
                continue

            #mark as finalised
            visited.add((r,c))

            #Reached bottom -right ! , since it is a minheap then this is a minimum effort 
            if r== rows -1 and c == cols -1:
                return effort

            #check all 4 neighbours
            for dr, dc in directions:
                nr,nc = r + dr, c + dc

                # same boundry check from island perimeter 
                if 0 <= nr < rows and 0<= nc < cols and (nr,nc) not in visited:
                    diff = abs(heights[nr][nc]- heights[r][c])
                    new_eff = max(effort,diff)
                    heapq.heappush(min_heap,(new_eff, nr,nc))
        return 0 
        