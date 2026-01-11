class BingoRuleEngine:
    def __init__(self, size: int):
        self.size = size

    def check_completed_lines(self, marked, already_completed):
        newly_completed = []

        # rows
        for r in range(self.size):
            if all(marked[r][c] for c in range(self.size)):
                key = f"row-{r}"
                if key not in already_completed:
                    newly_completed.append(key)

        # columns
        for c in range(self.size):
            if all(marked[r][c] for r in range(self.size)):
                key = f"col-{c}"
                if key not in already_completed:
                    newly_completed.append(key)

        # main diagonal
        if all(marked[i][i] for i in range(self.size)):
            if "diag-main" not in already_completed:
                newly_completed.append("diag-main")

        # anti diagonal
        if all(marked[i][self.size - 1 - i] for i in range(self.size)):
            if "diag-anti" not in already_completed:
                newly_completed.append("diag-anti")

        return newly_completed
