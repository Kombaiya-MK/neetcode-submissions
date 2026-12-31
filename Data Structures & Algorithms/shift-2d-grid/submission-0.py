class Solution:
    def shiftGrid(self, grid: List[List[int]], k: int) -> List[List[int]]:
        
        rows = len(grid)
        cols = len(grid[0])

        ans = [[0] * (cols) for _ in range(rows)]

        for r in range(rows):
            for c in range(cols):

                oldIndex = r * cols + c

                newIndex = (oldIndex + k) % (rows * cols)

                newRow = newIndex // cols
                newCol = newIndex % cols

                ans[newRow][newCol] = grid[r][c]
        return ans