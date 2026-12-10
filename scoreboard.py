import json


class Scoreboard:
    def __init__(self, filename="data.txt"):
        self.filename = filename
        self.scores = self.load_scores()

    def load_scores(self):
        try:
            with open(self.filename, "r", encoding="utf-8") as file:
                data = json.load(file)
                return data if isinstance(data, dict) else {}
        except (FileNotFoundError, json.JSONDecodeError):
            # Si data.txt n'existe pas encore ou est vide, on démarre avec un dictionnaire vide
            return {}

    def save_scores(self):
        with open(self.filename, "w", encoding="utf-8") as file:
            json.dump(self.scores, file, indent=4)

    def add_score(self, player_name, score):
        if player_name in self.scores:
            self.scores[player_name] += score
        else:
            self.scores[player_name] = score
        self.save_scores()

    def get_score(self, player_name):
        return self.scores.get(player_name, 0)

    def get_all_scores(self):
        return self.scores

    def max_score(self):
        if not self.scores:
            return None, 0
        max_player = max(self.scores, key=self.scores.get)
        return max_player, self.scores[max_player]