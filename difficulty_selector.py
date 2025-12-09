from ui import Button
class DifficultySelector:
    def __init__(self, show_very_hard = False):
        self.button_play = Button(320, 400, "JUGAR")  # objeto de la clse Button


    def events(self):
        if self.button_easy.clicked:
            return 'easy'
        elif self.button_mediun.clicked:
            return 'medium'
        if self.button_hard.clicked:
            return 'hard'
        if self.button_very_hard.clicked:
            return 'very hard'

    def update(self):
        self.button_easy.update()
        self.button_medium.update()
        self.button_very.update()
        if self.show_very_hard()






