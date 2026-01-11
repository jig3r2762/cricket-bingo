import random
from Game.rule_registry import RULES


def generate_board(rules, size=4):
    """
    Generate a balanced 4x4 board with difficulty constraints:
    - At least 1 EASY row (4 EASY rules)
    - At least 1 MEDIUM row (4 MEDIUM rules)
    - At most 1 HARD row (4 HARD rules max)
    - Remaining cells filled with balanced distribution
    """
    if len(rules) < size * size:
        raise ValueError("Not enough rules to generate board")

    # Separate rules by difficulty
    easy_rules = [r for r in rules if r.difficulty == "EASY"]
    medium_rules = [r for r in rules if r.difficulty == "MEDIUM"]
    hard_rules = [r for r in rules if r.difficulty == "HARD"]

    # Validate we have enough rules of each difficulty
    if len(easy_rules) < size:
        raise ValueError(f"Not enough EASY rules (need {size}, have {len(easy_rules)})")
    if len(medium_rules) < size:
        raise ValueError(f"Not enough MEDIUM rules (need {size}, have {len(medium_rules)})")

    selected = []
    
    # Step 1: Select 1 full EASY row (4 rules)
    selected.extend(random.sample(easy_rules, size))
    
    # Step 2: Select 1 full MEDIUM row (4 rules)
    selected.extend(random.sample(medium_rules, size))
    
    # Step 3: Select at most 1 HARD row (0-4 rules, randomly decide)
    # With 50% probability, add a HARD row (4 rules)
    # Otherwise, fill with MEDIUM rules
    use_hard_row = random.random() < 0.5 and len(hard_rules) >= size
    
    if use_hard_row:
        selected.extend(random.sample(hard_rules, size))
        remaining_needed = size * size - len(selected)
    else:
        remaining_needed = size * size - len(selected)
    
    # Step 4: Fill remaining cells with balanced distribution
    # Prefer MEDIUM rules, but allow some EASY if needed
    remaining_easy = [r for r in easy_rules if r not in selected]
    remaining_medium = [r for r in medium_rules if r not in selected]
    
    # Fill remaining: 70% MEDIUM, 30% EASY (to maintain balance)
    for _ in range(remaining_needed):
        if remaining_medium and (not remaining_easy or random.random() < 0.7):
            rule = random.choice(remaining_medium)
            remaining_medium.remove(rule)
        elif remaining_easy:
            rule = random.choice(remaining_easy)
            remaining_easy.remove(rule)
        else:
            # Fallback: use any remaining rule
            remaining_all = [r for r in rules if r not in selected]
            if remaining_all:
                rule = random.choice(remaining_all)
            else:
                raise ValueError("Not enough unique rules to fill board")
        selected.append(rule)
    
    # Shuffle selected rules to randomize positions
    random.shuffle(selected)
    
    # Build 4x4 board
    board = []
    idx = 0
    for _ in range(size):
        row = []
        for _ in range(size):
            row.append(selected[idx])
            idx += 1
        board.append(row)
    
    return board
