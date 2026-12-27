import pickle
import os

HISCORE_SAVE_PATH = os.path.join(os.path.abspath(os.path.dirname(__file__)), "scores")
HISCORE_SAVE_FILE = os.path.join(HISCORE_SAVE_PATH, "hiscores.dat")
class Game():
    def __init__(self, rows, cols):
        self.game_over = False
        self.rows = rows
        self.cols = cols
        self.score_value = 0
        self.hiscore = 0
        self.hiscores = {}
        self.load_hiscore()

    def load_hiscore(self):
        # load the previous score if it exists
        try:
            with open(HISCORE_SAVE_FILE, 'rb') as file:
                self.hiscores = pickle.load(file)
                self.hiscore = self.hiscores[f"{self.rows}{self.cols}"]
                file.close()
        except:
            pass

    def save_hiscore(self):
        if not os.path.exists(HISCORE_SAVE_PATH):
            os.mkdir(HISCORE_SAVE_PATH)

        self.hiscores[f"{self.rows}{self.cols}"] = self.hiscore
        with open(HISCORE_SAVE_FILE, 'wb') as file:
            pickle.dump(self.hiscores, file)
            file.close()

    def update_score(self, added_score):
        self.score_value += added_score
        self.update_hiscore()

    def update_hiscore(self):
        if self.score_value > self.hiscore:
            self.hiscore = self.score_value