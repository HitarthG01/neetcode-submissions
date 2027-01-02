class Solution:
    def maxArea(self, heights: List[int]) -> int:
        p1=maxarea=0
        p2=len(heights)-1
        maxarea=(p2-p1)*(min(heights[p1],heights[p2]))

        while p1<p2:
            if heights[p1]<=heights[p2]:
                p1=p1+1
            elif heights[p1]>heights[p2]:
                p2=p2-1

            if maxarea<=((p2-p1)*(min(heights[p1],heights[p2]))):
                maxarea=(p2-p1)*(min(heights[p1],heights[p2]))
                
        return maxarea






