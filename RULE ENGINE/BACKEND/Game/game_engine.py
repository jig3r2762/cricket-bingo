from Game.rule_engine import BingoRuleEngine


class BingoGame:
    def __init__(self, players, board):
        self.players = players
        self.current_index = 0

        self.board = board

        self.marked = [[False] * 4 for _ in range(4)]
        self.completed_lines = set()
        self.game_over = False

        self.rule_engine = BingoRuleEngine(4)

        # Ensure the first player has at least one valid move
        self._advance_to_valid_player()

    def has_valid_move(self, player):
        """
        Check if player matches any unmarked rule on the board.
        Returns True if player can make at least one valid guess.
        """
        if not player:
            return False

        for r in range(4):
            for c in range(4):
                if not self.marked[r][c]:
                    rule = self.board[r][c]
                    if rule.evaluate(player):
                        return True
        return False

    def _advance_to_valid_player(self):
        """
        Advance current_index until we find a player with at least one valid move,
        or until we run out of players. This ensures every announced player
        can match at least one unmarked cell on the board.
        """
        if self.game_over:
            return

        skipped_count = 0
        max_skips = len(self.players)  # Prevent infinite loop

        while self.current_index < len(self.players) and skipped_count < max_skips:
            player = self.players[self.current_index]
            if self.has_valid_move(player):
                # Found a player with valid moves
                return
            # Skip this player silently
            self.current_index += 1
            skipped_count += 1

        # If we've exhausted all players with no valid moves, game ends
        if self.current_index >= len(self.players):
            self.game_over = True

    def current_player(self):
        if self.current_index >= len(self.players):
            return None
        return self.players[self.current_index]

    def skip_player(self):
        """
        Skip the current player and advance to the next valid player.
        """
        if self.game_over:
            return
        self.current_index += 1
        self._advance_to_valid_player()

    def remaining_players(self):
        """
        Count remaining players who have at least one valid move.
        """
        if not self.players:
            return 0

        count = 0
        for i in range(self.current_index + 1, len(self.players)):
            player = self.players[i]
            if self.has_valid_move(player):
                count += 1
        return count

    def guess(self, row: int, col: int):
        # Game over check
        if self.game_over:
            return {"correct": False, "marked": self.marked, "game_over": True}

        # bounds
        if row < 0 or col < 0 or row >= 4 or col >= 4:
            return {"correct": False, "marked": self.marked}

        # already used cell
        if self.marked[row][col]:
            return {"correct": False, "marked": self.marked}

        player = self.current_player()

        # No player available (all exhausted)
        if not player:
            self.game_over = True
            return {"correct": False, "marked": self.marked, "game_over": True}

        rule = self.board[row][col]

        correct = rule.evaluate(player)

        newly_completed = []
        if correct:
            self.marked[row][col] = True
            # Check for newly completed lines after marking
            newly_completed = self.rule_engine.check_completed_lines(
                self.marked, self.completed_lines
            )
            # Update completed_lines set with newly completed lines
            self.completed_lines.update(newly_completed)

            # Game over when first bingo is achieved
            if len(self.completed_lines) >= 1:
                self.game_over = True

        # move to next player (only if game not over)
        if not self.game_over:
            self.skip_player()

        return {
            "correct": correct,
            "row": row,
            "col": col,
            "marked": self.marked,
            "newly_completed": newly_completed,
            "game_over": self.game_over,
        }
