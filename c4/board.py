def create_board(cols: int = 7, rows: int = 6) -> list[list[str]]:
    return [["*" for _ in range(cols)] for _ in range(rows)]

def column_is_full(board: list[list[str]], col: int) -> bool:
    for i in board:
        if col[i]=="*":
            return False
        return True
def drop_disc(board: list[list[str]], col: int, mark: str) -> tuple[int,int] | None:
    for i,j in enumerate(board):
        for x,y in enumerate(j):
            pass


def legal_moves(board: list[list[str]]) -> list[int]:
    for i, j in enumerate(board):
        for x, y in enumerate(j):
            pass
def render(board: list[list[str]], one_based_cols: bool = True) -> str:
    for i in board:
        return "|".join(i)


a=[[1,2,3],[4,5,6],[7,8,9]]
b=create_board()
print(b)
print(render(b))