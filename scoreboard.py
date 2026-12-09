class Scoreboard:
    def __init__(self):
        self.scores = {}

    def add_score(self, player_name, score):
        if player_name in self.scores:
            self.scores[player_name] += score
        else:
            self.scores[player_name] = score

    def get_score(self, player_name):
        return self.scores.get(player_name, 0)

    def get_all_scores(self):
        return self.scores

    def max_score(self):
        if not self.scores:
            return None, 0
        max_player = max(self.scores, key=self.scores.get)
        return max_player, self.scores[max_player]