class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        
        
        seencols = [set() for i in range(9)] 
        for i in range(len(board)):
            seenrow = set()
            if i%3==0:
                #print("nxt")
                seenbox = [set(),set(),set()]
            for j in range(len(board[i])):
                #print(board[i][j])
                if board[i][j]==".":
                    
                    continue
                elif board[i][j] in seenrow or board[i][j] in seencols[j] or board[i][j] in seenbox[j//3] :
                    print(seenrow,i,j,board[i][j],sep="\n")
                    return False
                
                else:
                    print(seenbox)
                    seenrow.add(board[i][j])
                    seencols[j].add(board[i][j])
                    seenbox[j//3].add(board[i][j])

        
        return True