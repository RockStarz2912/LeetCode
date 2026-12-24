class Solution:
    def tictactoe(self, moves: list[list[int]]) -> str:
        n= 3
        rows, cols = [0] * n, [0] * n
        diag = anti = 0

        for i, (r, c) in enumerate(moves):
            p = 1 if i % 2 == 0 else -1  # A moves on even turns

            rows[r] += p
            cols[c] += p
            if r == c:
                diag += p
            if r + c == n - 1:
                anti += p

            if n in map(abs, (rows[r], cols[c], diag, anti)):
                return "A" if p == 1 else "B"

        return "Draw" if len(moves) == n * n else "Pending"