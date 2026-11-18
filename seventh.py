from abc import ABC, abstractmethod

class Piece(ABC):
    def __init__(self, color, position):
        """
        Vytvoří novou figurku.

        color - barva figurky, 'white' (bílá) nebo 'black' (černá)
        position - kde figurka stojí, zapsané jako (řádek, sloupec)
        """
        self.__color = color
        self.__position = position

    @abstractmethod
    def possible_moves(self):
        """
        Zjistí, kam může figurka táhnout.
        Každá figurka (podtřída) si tuto metodu napíše po svém.

        Vrátí seznam polí, např. [(3, 4), (5, 6)].
        """
        pass

    @staticmethod
    def is_position_on_board(position):
        return 1 <= position[0] <= 8 and 1 <= position[1] <= 8

    @property
    def color(self):
        return self.__color

    @property
    def position(self):
        return self.__position

    @position.setter
    def position(self, new_postion):
        self.__position = new_postion

    def __str__(self):
        return f'Piece({self.color}) at position {self.position}'


class Pawn(Piece):
    def possible_moves(self):
        row, col = self.position
        if self.color == 'white':
            move = (row + 1, col)
        else:
            move = (row - 1, col)

        if self.is_position_on_board(move):
            return [move]
        return []

    def __str__(self):
        return f'Pawn({self.color}) at position {self.position}'


class Knight(Piece):
    def possible_moves(self):
        """
        Zjistí, kam může táhnout jezdec (skok do tvaru L).
        """
        row, col = self.position
        moves = [
            (row + 2, col + 1), (row + 2, col - 1),
            (row - 2, col + 1), (row - 2, col - 1),
            (row + 1, col + 2), (row + 1, col - 2),
            (row - 1, col + 2), (row - 1, col - 2)
        ]
        # nechá jen tahy, které jsou na šachovnici
        final_moves = []
        for move in moves:
            if self.is_position_on_board(move):
                final_moves.append(move)
        return final_moves

    def __str__(self):
        return f'Knight({self.color}) at position {self.position}'


class Bishop(Piece):
    def possible_moves(self):
        row, col = self.position
        final_moves = []
        for r in range(1, 9):
            for c in range(1, 9):
                if abs(r - row) == abs(c - col) and r != row:
                    final_moves.append((r, c))
        return final_moves

    def __str__(self):
        return f'Bishop({self.color}) at position {self.position}'


class Rook(Piece):
    def possible_moves(self):
        row, col = self.position
        final_moves = []
        for r in range(1, 9):
            for c in range(1, 9):
                if (r == row or c == col) and (r, c) != (row, col):
                    final_moves.append((r, c))
        return final_moves

    def __str__(self):
        return f'Rook({self.color}) at position {self.position}'


class Queen(Piece):
    def possible_moves(self):
        row, col = self.position
        final_moves = []
        for r in range(1, 9):
            for c in range(1, 9):
                if (r, c) == (row, col):
                    continue
                if r == row or c == col or abs(r - row) == abs(c - col):
                    final_moves.append((r, c))
        return final_moves

    def __str__(self):
        return f'Queen({self.color}) at position {self.position}'


class King(Piece):
    def possible_moves(self):
        row, col = self.position
        final_moves = []
        for r in range(1, 9):
            for c in range(1, 9):
                if abs(r - row) <= 1 and abs(c - col) <= 1 and (r, c) != (row, col):
                    final_moves.append((r, c))
        return final_moves

    def __str__(self):
        return f'King({self.color}) at position {self.position}'


if __name__ == "__main__":
    piece = Knight("black", (1, 2))
    print(piece)
    print(piece.possible_moves())