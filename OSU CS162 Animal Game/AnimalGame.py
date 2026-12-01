# Author: Daniel Esporma
# GitHub username: espormad
# Date: 3/13/26
# Description: Classes that govern and manage AnimalGame.

class Piece:
    """
    Represents a generic game piece.

    Responsibilities:
        Store team color of the piece.
        Validates piece movements.

    Communication:
        Communicates with the AnimalGame class for piece positions and piece movements.
    """

    def __init__(self, color):
        """
        Initializes the piece with a team color.

        Parameters:
            color (str): The team color ('TANGERINE' or 'AMETHYST').
        """
        self._color = color

    def get_color(self):
        """
        Returns the color of the piece.

        Returns:
            str: The color of the piece.
        """
        return self._color

    def is_primarily_orthogonal(self):
        """
        Identify if the piece's primary movement is orthogonal.

        Returns:
            bool: True if the piece is primarily orthogonal, False otherwise.
        """
        return False

    def check_movement(self, start_row, start_col, end_row, end_col, row_diff, col_diff, distance, board):
        """
        Validates that piece movement follow rules for given piece type.
        Defaults to False, overridden by piece subclasses.

        Parameters:
             start_row (int): Row of the start square.
             start_col (int): Column of the start square.
             end_row (int): Row of the end square.
             end_col (int): Column of the end square.
             row_diff (int): Difference between start_row and end_row.
             col_diff (int): Difference between start_col and end_col.
             distance (int): The greater distance of row_diff and col_diff.
             board (list): The 2D list (list of lists) representing the board.

        Returns:
            bool: True if the move is legal, False otherwise.
        """
        return False

    def check_movement_helper(self, start_row, start_col, end_row, end_col, board):
        """
        Reduces parameters sent by AnimalGame.make_move() to trigger Pieces.check_movement().
        Calculates row_diff, col_diff, and distance for check_movement.
        Calls check_movement.

        Parameters:
             start_row (int): Row of the start square.
             start_col (int): Column of the start square.
             end_row (int): Row of the end square.
             end_col (int): Column of the end square.
             board (list): The 2D list (list of lists) representing the board.

        Returns:
             row_diff (int): Difference between start_row and end_row.
             col_diff (int): Difference between start_col and end_col.
             distance (int): The greater distance of row_diff and col_diff.
        """
        # Calculate distance traveled by row and column
        row_diff = end_row - start_row
        col_diff = end_col - start_col
        distance = max(abs(row_diff), abs(col_diff))

        return self.check_movement(start_row, start_col, end_row, end_col, row_diff, col_diff, distance, board)

    def is_beluga(self):
        """
        Checks if piece is beluga.

        Returns:
            bool: True if the piece is beluga, False otherwise.
        """
        return False


class Pika(Piece):
    """
    Represents the Pika piece.

    Responsibilities:
        Ensures sliding orthogonal movement up to a distance of 4.
        Checks for obstructions along piece's path.
    """

    def __init__(self, color):
        """
        Initializes a Pika piece with a color.
        """
        super().__init__(color)

    def is_primarily_orthogonal(self):
        """
        Defaults to True for Pika.
        """
        return True

    def check_movement(self, start_row, start_col, end_row, end_col, row_diff, col_diff, distance, board):
        """
        Logic for orthogonal sliding up to distance 4.
        """
        # Define movement conditions
        is_diagonal = (abs(row_diff) == abs(col_diff))
        is_orthogonal = (abs(row_diff) == 0 or abs(col_diff) == 0)

        # Allow up to 4 square orthogonal movement
        if is_orthogonal:
            if distance > 4:
                return False

        # Allow only up to 1 square diagonal movement
        elif is_diagonal:
            if distance > 1:
                return False

        # Block movements not defined as above
        else:
            return False

        # Iterate through squares along travel path to find blocking pieces
        # Identify direction of horizontal travel
        if row_diff == 0:
            row_step = 0
        else:
            row_step = row_diff // abs(row_diff)

        # Identify direction of vertical travel
        if col_diff == 0:
            col_step = 0
        else:
            col_step = col_diff // abs(col_diff)

        # Set starting points for iterative search
        current_row = start_row + row_step
        current_col = start_col + col_step

        # Iterate through neighboring squares along travel path (excluding destination) for blocking pieces
        while (current_row, current_col) != (end_row, end_col):
            if board[current_row][current_col] is not None:
                return False  # Path is blocked
            current_row += row_step
            current_col += col_step

        return True


class Trilobite(Piece):
    """
    Represents the Trilobite piece.

    Responsibilities:
        Ensures sliding diagonal movement up to a distance of 2.
        Checks for obstructions along piece's path.
    """

    def __init__(self, color):
        """
        Initializes a Trilobite piece with a color.
        """
        super().__init__(color)

    def is_primarily_orthogonal(self):
        """
        Defaults to False for Trilobite.
        """
        return False

    def check_movement(self, start_row, start_col, end_row, end_col, row_diff, col_diff, distance, board):
        """
        Logic for diagonal sliding up to distance 2.
        """
        # Define movement conditions
        is_diagonal = (abs(row_diff) == abs(col_diff))
        is_orthogonal = (abs(row_diff) == 0 or abs(col_diff) == 0)

        # Allow up to 2 square diagonal movement
        if is_diagonal:
            if distance > 2:
                return False

        # Allow only up to 1 square orthogonal movement
        elif is_orthogonal:
            if distance > 1:
                return False

        # Block movements not defined as above
        else:
            return False

        # Iterate through squares along travel path to find blocking pieces
        # Identify direction of horizontal travel
        if row_diff == 0:
            row_step = 0
        else:
            row_step = row_diff // abs(row_diff)

        # Identify direction of vertical travel
        if col_diff == 0:
            col_step = 0
        else:
            col_step = col_diff // abs(col_diff)

        # Set starting points for iterative search
        current_row = start_row + row_step
        current_col = start_col + col_step

        # Iterate through neighboring squares along travel path (excluding destination) for blocking pieces
        while (current_row, current_col) != (end_row, end_col):
            if board[current_row][current_col] is not None:
                return False  # Path is blocked
            current_row += row_step
            current_col += col_step

        return True


class Wombat(Piece):
    """
    Represents the Wombat piece.
    Does not need to check for obstructions along piece's path due to maximum distance of 1 square.

    Responsibilities:
        Ensures jumping orthogonal movement with a distance of 1.
    """

    def __init__(self, color):
        """
        Initializes a Wombat piece with a color.
        """
        super().__init__(color)

    def is_primarily_orthogonal(self):
        """
        Defaults to True for Wombat.
        """
        return True

    def check_movement(self, start_row, start_col, end_row, end_col, row_diff, col_diff, distance, board):
        """
        Logic for orthogonal jumping distance 1.
        """
        # Define movement conditions
        is_diagonal = (abs(row_diff) == abs(col_diff))
        is_orthogonal = (abs(row_diff) == 0 or abs(col_diff) == 0)

        # Allow only up to 1 square orthogonal movement
        if is_orthogonal:
            if distance > 1:
                return False

        # Allow up to 1 square diagonal movement
        elif is_diagonal:
            if distance > 1:
                return False

        # Block movements not defined as above
        else:
            return False

        return True


class Beluga(Piece):
    """
    Represents the Beluga piece.
    Does not need to check for obstructions along piece's path due to jumping locomotion.

    Responsibilities:
        Ensures jumping diagonal movement with a distance of 3.
    """

    def __init__(self, color):
        """
        Initializes a Beluga piece with a color.
        """
        super().__init__(color)

    def is_primarily_orthogonal(self):
        """
        Defaults to False for Beluga.
        """
        return False

    def check_movement(self, start_row, start_col, end_row, end_col, row_diff, col_diff, distance, board):
        """
        Logic for diagonal jumping distance 3.
        """
        # Define movement conditions
        is_diagonal = (abs(row_diff) == abs(col_diff))
        is_orthogonal = (abs(row_diff) == 0 or abs(col_diff) == 0)

        # Allow only 3 square diagonal movement
        if is_diagonal:
            if distance != 3:
                return False

        # Allow only up to 1 square orthogonal movement
        elif is_orthogonal:
            if distance > 1:
                return False

        # Block movements not defined as above
        else:
            return False

        return True

    def is_beluga(self):
        """
        Defaults to True for Beluga.
        """
        return True


class AnimalGame:
    """
    Class to start and manage a game of AnimalGame and enforce gameplay rules.

    Responsibilities:
        Initializes and manages 7x7 board and piece placement.
        Tracks game state.
        Translates algebraic notation to list indices to update board.
        Validates piece movements.

    Communication:
        Communicates with Piece subclasses for movement validation logic.
    """

    def __init__(self):
        """
        Initializes the 7x7 board.
        Sets the starting pieces for both players.
        Sets game_state to "UNFINISHED".
        Sets current_turn to "TANGERINE".
        """
        # Initialize 7x7 board with None as each element
        self._board = []

        for row in range(0, 7):
            empty_row = [None, None, None, None, None, None, None]
            self._board.append(empty_row)

        # Initialize current turn
        self._current_turn = 'TANGERINE'

        # Initialize game state
        self._game_state = 'UNFINISHED'

        # Set up pieces at top and bottom of board
        piece_order = [Pika, Trilobite, Wombat, Beluga, Wombat, Trilobite, Pika]

        for column in range(0, 7):
            # Place Tangerine pieces in row 1
            self._board[0][column] = piece_order[column]('TANGERINE')

            # Place Amethyst pieces in row 7
            self._board[6][column] = piece_order[column]('AMETHYST')

    def get_game_state(self):
        """
        Returns the current state of the game.

        Returns:
            str: "UNFINISHED", "TANGERINE_WON", or "AMETHYST_WON".
        """
        return self._game_state

    def position_convert(self, position_string):
        """
        Converts algebraic notation ("a1") to list indices ("a", 1).

        Parameters:
            position_string (str): The square in "a1"-"g7" format.

        Returns:
            tuple: (row_index, column_index).
        """
        # Convert the first character to a column index
        column_alphabet = 'abcdefg'

        column_index = 0

        for letter in column_alphabet:
            if letter != position_string[0]:
                column_index += 1
            else:
                break

        # Convert the second character to a row index
        row_index = int(position_string[1]) - 1

        return (row_index, column_index)

    def make_move(self, move_from, move_to):
        """
        Attempts to move a piece from one square to another.

        Parameters:
            move_from (str): The starting square in algebraic notation.
            move_to (str): The destination square in algebraic notation.

        Returns:
            bool: True if the move was successful and turn updated. If else, return False.
        """
        # Reject move request if game has ended
        if self._game_state != 'UNFINISHED':
            return False

        # Convert start and end coordinates to row and column indices
        start_row, start_column = self.position_convert(move_from)
        end_row, end_column = self.position_convert(move_to)

        # Identify location of piece moving in this turn
        moving_piece = self._board[start_row][start_column]

        # If specified location is empty, reject move request
        if moving_piece is None:
            return False

        # If piece in specified location is opponent color, reject move request
        if moving_piece.get_color() != self._current_turn:
            return False

        # Reject move request if move is illegal
        if moving_piece.check_movement_helper(start_row, start_column, end_row, end_column, self._board) is False:
            return False

        # Execute move
        target_location = self._board[end_row][end_column]

        # If destination is not empty
        if target_location is not None:

            # Reject if piece is friendly
            if target_location.get_color() == self._current_turn:
                return False

            # Check if target piece was Beluga. End game if capture opponent Beluga.
            if target_location.is_beluga() is True:
                if self._current_turn == 'TANGERINE':
                    self._game_state = 'TANGERINE_WON'
                else:
                    self._game_state = 'AMETHYST_WON'

                # Update board, return
                self._board[end_row][end_column] = moving_piece
                self._board[start_row][start_column] = None

                return True

        # Move piece to destination
        self._board[end_row][end_column] = moving_piece

        # Update starting point
        self._board[start_row][start_column] = None

        # Update turn
        if self._game_state == 'UNFINISHED':
            if self._current_turn == 'TANGERINE':
                self._current_turn = 'AMETHYST'
            else:
                self._current_turn = 'TANGERINE'

        return True


import unittest

class TestAnimalGame(unittest.TestCase):
    """
    Unit tests for AnimalGame piece movement, rule logic, turn logic, and game state management.
    """

    def test_piece_move_distances(self):
        """
        Tests that sliding pieces can move less than max distance.
        Tests that jumping pieces can only move max distance.
        """
        # Initialize game
        game = AnimalGame()

        # Tangerine Pika from a1 to a2.
        self.assertTrue(game.make_move('a1', 'a2'))

        # Amethyst Beluga from d7 to d5.
        self.assertFalse(game.make_move('d7', 'd5'))

    def test_piece_secondary_directions(self):
        """
        Tests that diagonal movement pieces can move no more than 1 square orthogonally.
        Tests that orthogonal movement pieces can move no more than 1 square diagonally.
        """
        # Initialize game
        game = AnimalGame()

        # Tangerine Wombat from c1 to b2.
        self.assertTrue(game.make_move('c1', 'b2'))

        # Amethyst Trilobite from b7 to b5.
        self.assertFalse(game.make_move('b7', 'b5'))

        # Amethyst Trilobite from b7 to b6.
        self.assertTrue(game.make_move('b7', 'b6'))

        # Tangerine Wombat from b2 to d4.
        self.assertFalse(game.make_move('c1', 'd4'))

    def test_piece_jump_over_others(self):
        """
        Tests that jumping pieces are not blocked by pieces in between.
        """
        # Initialize game
        game = AnimalGame()

        # Tangerine Wombat from e1 to e2.
        game.make_move('e1', 'e2')

        # Amethyst Pika from a7 to a6.
        game.make_move('a7', 'a6')

        # Tangerine Beluga from d1 to g4. Jumps over Tangerine Wombat.
        self.assertTrue(game.make_move('d1', 'g4'))

    def test_friendly_fire(self):
        """
        Tests that friendly pieces cannot be captured.
        """
        # Initialize game
        game = AnimalGame()

        # Tangerine Pika from a1 to b1. Attempts to capture Tangerine Trilobite.
        self.assertFalse(game.make_move('a1', 'b1'))

    def test_capture_opponent(self):
        """
        Tests that opponent pieces can be captured.
        """
        # Initialize game
        game = AnimalGame()

        # Tangerine Pika from a1 to a5.
        game.make_move('a1', 'a5')

        # Amethyst Pika from a7 to a6.
        game.make_move('a7', 'a6')

        # Tangerine Pika from a5 to a6. Captures Amethyst Pika.
        self.assertTrue(game.make_move('a5', 'a6'))

    def test_turn_order(self):
        """
        Tests that the turn order changes after each player's turn.
        """
        # Initialize game
        game = AnimalGame()

        # Tangerine Pika from a1 to a2.
        self.assertTrue(game.make_move('a1', 'a2'))

        # Tangerine Pika from a2 to a3.
        self.assertFalse(game.make_move('a2', 'a3'))

        # Amethyst Pika from g7 to g6.
        self.assertTrue(game.make_move('g7', 'g6'))

    def test_game_state_during(self):
        """
        Tests that game_state="UNFINISHED" during gameplay.
        """
        # Initialize game
        game = AnimalGame()

        # Game in progress
        self.assertEqual(game.get_game_state(), 'UNFINISHED')

    def test_game_state_win_Tangerine(self):
        """
        Tests that TANGERINE wins when Amethyst Beluga is captured.
        """
        # Initialize game
        game = AnimalGame()

        # Initialize game
        game = AnimalGame()

        # Tangerine Pika from a1 to a5.
        game.make_move('a1', 'a5')

        # Amethyst Beluga from d7 to d6.
        game.make_move('d7', 'd6')

        # Tangerine Pika from a5 to c5.
        game.make_move('a5', 'c5')

        # Amethyst Beluga from d6 to d5.
        game.make_move('d6', 'd5')

        # Tangerine Pika from c5 to d5.Captures Amethyst Beluga.
        game.make_move('c5', 'd5')

        # Game is finished with TANGERINE as winner.
        self.assertEqual(game.get_game_state(), 'TANGERINE_WON')

        # Amethyst Pika from g7 to g6.
        self.assertFalse(game.make_move('g7', 'g6'))

    def test_game_state_win_Amethyst(self):
        """
        Tests that TANGERINE wins when Amethyst Beluga is captured.
        """
        # Initialize game
        game = AnimalGame()

        # Tangerine Beluga from d1 to g4.
        game.make_move('d1', 'g4')

        # Amethyst Pika from g7 to g4. Captures Tangerine Beluga
        game.make_move('g7', 'g4')

        # Game is finished with AMETHYST as winner.
        self.assertEqual(game.get_game_state(), 'AMETHYST_WON')

        # Tangerine Pika from a1 to a2.
        self.assertFalse(game.make_move('a1', 'a2'))


if __name__ == '__main__':
    unittest.main()