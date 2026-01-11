import random
from Game.game_engine import BingoGame
from Game.board import generate_board
from Game.rule_registry import RULES
from main_loader import load_players

# Maximum number of players in a game
MAX_PLAYERS = 32


def filter_eligible_players(players, board):
    """
    Filter players to only those who match at least one rule on the board.
    A player is eligible if ANY rule.evaluate(player) == True.
    """
    eligible = []
    
    # Flatten board to get all rules
    all_rules = []
    for row in board:
        for rule in row:
            all_rules.append(rule)
    
    # Check each player against all rules
    for player in players:
        # Player is eligible if they match at least one rule
        for rule in all_rules:
            if rule.evaluate(player):
                eligible.append(player)
                break  # Found a match, no need to check other rules
    
    return eligible


class GameService:
    def __init__(self):
        self.game = None
        self.wildcards_left = 1

    def start_game(self):
        # Step 1: Generate board FIRST
        board = generate_board(RULES, size=4)
        
        # Step 2: Load all players
        all_players = load_players()
        
        # Step 3: Filter players who match at least one rule on the board
        eligible_players = filter_eligible_players(all_players, board)
        
        # Step 4: Shuffle filtered players
        random.shuffle(eligible_players)
        
        # Step 5: Cap to MAX_PLAYERS
        capped_players = eligible_players[:MAX_PLAYERS]
        
        # Step 6: Create game with filtered players and pre-generated board
        self.game = BingoGame(capped_players, board)
        self.wildcards_left = 1  # Reset wildcards on new game
        return self.get_state()

    def next_player(self):
        if not self.game:
            return self.start_game()

        # Prevent advancing if game is over
        if self.game.game_over:
            return self.get_state()

        self.game.skip_player()
        
        # Auto-skip players with no valid moves
        player = self.game.current_player()
        while player and not self.game.has_valid_move(player) and not self.game.game_over:
            self.game.skip_player()
            player = self.game.current_player()

        return self.get_state()

    def guess(self, row: int, col: int):
        if not self.game:
            return self.start_game()

        # Prevent guesses if game is over
        if self.game.game_over:
            return self.get_state()

        result = self.game.guess(row, col)

        state = self.get_state()
        state.update(result)
        return state

    def use_wildcard(self):
        if not self.game:
            return self.start_game()

        # Prevent wildcard use if game is over
        if self.game.game_over:
            return self.get_state()
        
        # Check if wildcards available
        if self.wildcards_left <= 0:
            return self.get_state()

        # Find all unmarked cells
        unmarked = []
        for r in range(4):
            for c in range(4):
                if not self.game.marked[r][c]:
                    unmarked.append((r, c))
        
        if not unmarked:
            return self.get_state()  # Board full
        
        # Randomly select one unmarked cell
        row, col = random.choice(unmarked)
        
        # Mark the cell
        self.game.marked[row][col] = True
        
        # Check for newly completed lines after wildcard marking
        newly_completed = self.game.rule_engine.check_completed_lines(
            self.game.marked, self.game.completed_lines
        )
        # Update completed_lines set with newly completed lines
        self.game.completed_lines.update(newly_completed)
        
        # Game over when first bingo is achieved
        if len(self.game.completed_lines) >= 1:
            self.game.game_over = True
        
        # Decrease wildcard count
        self.wildcards_left -= 1
        
        # Advance to next player (only if game not over)
        if not self.game.game_over:
            self.game.skip_player()
            
            # Auto-skip players with no valid moves
            player = self.game.current_player()
            while player and not self.game.has_valid_move(player) and not self.game.game_over:
                self.game.skip_player()
                player = self.game.current_player()
        
        return self.get_state()

    def get_state(self):
        if not self.game:
            return self.start_game()

        player = self.game.current_player()

        return {
            "player": {"name": player.get("name") if player else None},
            "board": [[rule.label for rule in row] for row in self.game.board],
            "marked": self.game.marked,
            "completed_lines": list(self.game.completed_lines),
            "bingo_count": len(self.game.completed_lines),
            "remaining": self.game.remaining_players(),
            "wildcards_left": self.wildcards_left,
            "game_over": self.game.game_over,
        }
