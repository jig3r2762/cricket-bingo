class Rule:
    def __init__(self, rule_id, label, key, operator, value, difficulty="MEDIUM"):
        self.id = rule_id
        self.label = label
        self.key = key
        self.operator = operator
        self.value = value
        self.difficulty = difficulty  # "EASY", "MEDIUM", or "HARD"

    def evaluate(self, player):
        val = player.get(self.key)

        if val is None:
            return False

        # Normalize strings
        if isinstance(val, str):
            val = val.strip().upper()

        if isinstance(self.value, str):
            expected = self.value.strip().upper()
        else:
            expected = self.value

        # LIST membership (IPL teams)
        if self.operator == "in":
            if not isinstance(val, list):
                return False
            return expected in [v.upper() for v in val]

        # Boolean equality
        if self.operator == "==":
            return val == expected

        # Numeric comparisons
        if self.operator in (">", ">=", "<", "<="):
            try:
                v = int(val)
                c = int(expected)
            except:
                return False

            if self.operator == ">":
                return v > c
            if self.operator == ">=":
                return v >= c
            if self.operator == "<":
                return v < c
            if self.operator == "<=":
                return v <= c

        return False

