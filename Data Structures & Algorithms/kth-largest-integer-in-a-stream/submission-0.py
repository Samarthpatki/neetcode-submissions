import heapq

class KthLargest:

    def __init__(self, k: int, nums: List[int]):
        self.k = k 
        self.min_heap = nums 
        
        #heapify the existing list
        heapq.heapify(self.min_heap)

        #Remove the smaller ones 
        while len(self.min_heap) > k:
            heapq.heappop(self.min_heap)
        

    def add(self, val: int) -> int:
        heapq.heappush(self.min_heap,val)

        while len(self.min_heap) > self.k:
            heapq.heappop(self.min_heap)
        
        return self.min_heap[0]
        
