from pygame import *
from random import randint
from time import sleep
# load functions for working with fonts separately
 
# we need these pictures:
img_back = "eminem.jpg" # game background
img_bullet = "eminem.jpg" # bullet
img_hero = "eminem.jpg" # character
img_enemy = "eminem.jpg" # enemy
 
# Create the window
win_width = 700
win_height = 500
display.set_caption("Shooter do chaleira")
window = display.set_mode((win_width, win_height))
background = transform.scale(image.load(img_back), (win_width, win_height))
 
# parent class for other sprites
class GameSprite(sprite.Sprite):
  # class constructor
    def __init__(self, player_image, player_x, player_y, size_x, size_y, player_speed):
        # We call the class constructor (Sprite):
        sprite.Sprite.__init__(self)
 
        # each sprite must store an image property
        self.image = transform.scale(image.load(player_image), (size_x, size_y))
        self.speed = player_speed
 
        # each sprite must store the rect property it is inscribed in
        self.rect = self.image.get_rect()
        self.rect.x = player_x
        self.rect.y = player_y
 
  # method that draws the character in the window
    def reset(self):
        window.blit(self.image, (self.rect.x, self.rect.y))
 
class Enemy(GameSprite):
    def update(self):
        self.rect.y += self.speed
        if self.rect.y > win_height:
            self.rect.x = randint(40, win_width - 40)
            self.rect.y = 0
    def collision_update(self):
        self.rect.x = randint(40, win_width - 40)
        self.rect.y = 0

class Bullet(GameSprite):
    def update(self):
        self.rect.y += self.speed
        if self.rect.y < 0:
            self.kill()
        

bullets = list()

class Player(GameSprite):
    # method for controlling the sprite with keyboard arrows
    def update(self):
        keys = key.get_pressed()
        if keys[K_a] and self.rect.x > 5:
            self.rect.x -= self.speed
        if keys[K_d] and self.rect.x < win_width - 80:
            self.rect.x += self.speed
    def fire(self):
        bullet = Bullet(img_bullet, self.rect.centerx, self.rect.top, 15, 50, -15)
        bullets.append(bullet)
            
 
font.init()
fontPage = font.Font(None, 36)
score = 0
lives = 3


# create sprites
ship = Player(img_hero, 5, win_height - 100, 80, 100, 10)
 
enemy1 = Enemy(img_enemy, randint(40, win_width - 40), -40, 80, 50, randint(1, 10))

enemies = list()

for i in range(1, 6):
    enemy = Enemy(img_enemy, randint(40, win_width - 40), -40, 80, 50, randint(1, 10))
    enemies.append(enemy)

finish = False
# Main game loop:
run = True # the flag is cleared with the close window button
while run:
    # the press the Close button event
    for e in event.get():
        if e.type == QUIT:
            run = False
        if e.type == MOUSEBUTTONDOWN:
            ship.fire()

  # the game itself: sprite actions, checking the rules of the game, redrawing
    if not finish:
        # refresh background
        window.blit(background,(0,0))
 
        # producing sprite movements

        for i in range(len(enemies)):
            enemies[i].update()
            if sprite.collide_rect(ship, enemies[i]):
                lives -= 1
                enemies[i].collision_update()
                if lives == 0:
                    finish = True
        for i in range(len(enemies)):
                enemies[i].update()
                if enemies[i].rect.y > ship.rect.y:
                    score -= 1
                    enemies[i].collision_update()
        for i in range(len(enemies)):
            enemies[i].update()
            enemies[i].reset()
        # screen labels
        score_text = fontPage.render("Score: " + str(score), True, (0, 0, 0))
        window.blit(score_text, (10, 20))
        lives_text = fontPage.render("Lives:"+ str(lives), True, (0, 0, 0))
        window.blit(lives_text, (10, 50))

        # updating them at a new location on each iteration of the loop
        ship.update()
        ship.reset()
        for i in bullets:
            i.update()
            i.reset()   

        for i in enemies:
            for j in bullets:
                if sprite.collide_rect(i, j):
                    j.kill()
                    i.collision_update()
                    score += 1

        display.update()


    # the loop runs every 0.05 seconds
    time.delay(50)