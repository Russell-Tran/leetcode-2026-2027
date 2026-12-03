class Solution:
    def isValidSudoku(self, board: list[list[str]]) -> bool:
        for row in board:
            seen_for_row = set()
            for num in row:
                if num in seen_for_row and num != ".":
                    print("Caught at row = {}".format(row))
                    return False
                seen_for_row.add(num)
        
        for col_idx in range(len(board)):
            seen_for_col = set()
            for row_idx in range(len(board)):
                num = board[row_idx][col_idx]
                if num in seen_for_col and num != ".":
                    print("Caught at col_idx = {}".format(col_idx))
                    return False
                seen_for_col.add(num)

        # subgrids
        for i_origin in range(0, len(board), 3):
            for j_origin in range(0, len(board), 3):
                seen_for_subgrid = set()
                for i in range(3):
                    for j in range(3):
                        num = board[i_origin+i][j_origin+j]
                        if num in seen_for_subgrid and num != ".":
                            print("Print at i_origin = {}, j_origin = {}, i = {}, j = {}".format(i_origin, j_origin, i, j))
                            return False
                        seen_for_subgrid.add(num)

        return True