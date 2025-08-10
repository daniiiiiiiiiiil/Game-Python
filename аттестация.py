import arcade

SCREEN_WIDTH = 800
SCREEN_HEIGHT = 600
MOVEMENT_SPEED = 5

class Player(arcade.Sprite):
    def __init__(self):
        super().__init__(":resources:images/animated_characters/male_adventurer/maleAdventurer_idle.png")
        self.center_x = 100
        self.center_y = 100
        self.change_x = 0
        self.change_y = 0
        self.text = ""

    def update(self):
        self.center_x += self.change_x
        self.center_y += self.change_y

class PlatformerGame(arcade.Window):
    def __init__(self, width, height):
        super().__init__(width, height)
        self.player = None
        self.goal = None
        self.obstacle = None
        self.game_over = False

    def setup(self):
        self.player = Player()
        self.player.center_x = 100
        self.player.center_y = 100

        self.goal = arcade.Sprite(":resources:images/items/flagGreen2.png")
        self.goal.center_x = 700
        self.goal.center_y = 500

        self.obstacle = arcade.Sprite(":resources:images/tiles/stoneMid.png")
        self.obstacle.center_x = 400
        self.obstacle.center_y = 300

    def on_draw(self):
        arcade.start_render()
        if not self.game_over:
            self.player.draw()
            self.goal.draw()
            self.obstacle.draw()
        else:
            arcade.draw_text(self.text, SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2, arcade.color.RED, font_size=50, anchor_x="center")

    def on_update(self, delta_time):
        if not self.game_over:
            self.player.update()
            if arcade.check_for_collision(self.player, self.goal):
                self.game_over = True
                self.text = "Победа!"
            if arcade.check_for_collision(self.player, self.obstacle):
                self.game_over = True
                self.text = "Поражения"

    def on_key_press(self, key, modifiers):
        if key == arcade.key.UP:
            self.player.change_y = MOVEMENT_SPEED
        elif key == arcade.key.DOWN:
            self.player.change_y = -MOVEMENT_SPEED
        elif key == arcade.key.LEFT:
            self.player.change_x = -MOVEMENT_SPEED
        elif key == arcade.key.RIGHT:
            self.player.change_x = MOVEMENT_SPEED

    def on_key_release(self, key, modifiers):
        if key in [arcade.key.UP, arcade.key.DOWN]:
            self.player.change_y = 0
        elif key in [arcade.key.LEFT, arcade.key.RIGHT]:
            self.player.change_x = 0

def main():
    game = PlatformerGame(SCREEN_WIDTH, SCREEN_HEIGHT)
    game.setup()
    arcade.run()

if __name__ == "__main__":
    main()