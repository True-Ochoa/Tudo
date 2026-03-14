from pygame import *
import sys
 
#parameters of the image sprite
win_width = 700
win_height = 500
window = display.set_mode((win_width, win_height))
display.set_caption("catch")
background = transform.scale(image.load("background.png"), (win_width, win_height))
 
class GameSprite(sprite.Sprite):
    def __init__(self, img, x, y, speed):
        super().__init__()
 
        self.image = transform.scale(image.load(img), (40, 40))
        self.speed = speed
        self.rect = self.image.get_rect()
        self.rect.x = x
        self.rect.y = y
 
    def reset(self):
        window.blit(self.image, (self.rect.x, self.rect.y))   
 
class Player(GameSprite):
    def move(self):
        keys_pressed = key.get_pressed()
        if keys_pressed[K_LEFT] and self.rect.x > 5:
            self.rect.x -= self.speed
        if keys_pressed[K_RIGHT] and self.rect.x < win_width - 80:
            self.rect.x += self.speed
        if keys_pressed[K_UP] and self.rect.y > 5:
            self.rect.y -= self.speed
        if keys_pressed[K_DOWN] and self.rect.y < win_height -80:
            self.rect.y += self.speed
 
class Enemy(GameSprite):
    side = "left"
    def move(self):
        if self.rect.x <= 470:
            self.side = "right"
        if self.rect.x >= win_width - 85:
            self.side = "left"
        if self.side == "left":
            self.rect.x -= self.speed
        else:
            self.rect.x += self.speed
 
class Wall(sprite.Sprite):
    def __init__(self, color, x, y, width, height):
        super().__init__()
        self.color = color
        self.image = Surface((width, height))
        self.image.fill(self.color)
        self.rect = self.image.get_rect()
        self.rect.x = x
        self.rect.y = y
 
    def draw_wall(self, window):
        draw.rect(window, self.color, self.rect)
 
#Game characters
sprite1 = Player('sprite1.png', 5, win_height-80, 5)
sprite2 = Enemy('sprite2.png', win_width-80, 280, 2)
treasure = GameSprite('original.jpg', win_width-120, win_height-80, 0)
GREEN_COLOR = (154, 205, 50)
 
w1 = Wall(GREEN_COLOR, 100, 20 , 450, 10)  # horizontal
w2 = Wall(GREEN_COLOR, 100, 480, 350, 10)  # horizontal
w3 = Wall(GREEN_COLOR, 100, 20 , 10, 380)  # vertical
w4 = Wall(GREEN_COLOR, 200, 130, 10, 350)  # vertical
w5 = Wall(GREEN_COLOR, 450, 130, 10, 360)  # vertical
w6 = Wall(GREEN_COLOR, 300, 20, 10, 350)  # vertical
w7 = Wall(GREEN_COLOR, 390, 120, 130, 10)  # horizontal
 
font.init()
font = font.Font(None, 70)
win = font.render('YOU WIN!', True, (255, 215, 0))
lose = font.render('YOU LOSE!', True, (180, 0, 0))
 
#game loop
run = True
finish = False
clock = time.Clock()
FPS = 60
 
'''mixer.init()
mixer.music.load('jungles.ogg')
mixer.music.play()'''
 
while run:
    if finish != True:
        window.blit(background,(0, 0))
 
        sprite1.reset()
        sprite1.move()
        sprite2.reset()
        sprite2.move()
 
        w1.draw_wall(window)
        w2.draw_wall(window)
        w3.draw_wall(window)
        w4.draw_wall(window)
        w5.draw_wall(window)
        w6.draw_wall(window)
        w7.draw_wall(window)
 
        #Lost game
        if sprite.collide_rect(sprite1, sprite2) or sprite.collide_rect(sprite1, w1) or sprite.collide_rect(sprite1, w2) or sprite.collide_rect(sprite1, w3) or sprite.collide_rect(sprite1, w4) or sprite.collide_rect(sprite1, w5) or sprite.collide_rect(sprite1, w6) or sprite.collide_rect(sprite1, w7):
            finish = True
            window.blit(lose, (200, 200))
 
        #Won game
        if sprite.collide_rect(sprite1, treasure):
            finish = True
            window.blit(win, (200, 200))
 
        treasure.reset()
 
    display.update()
    clock.tick(FPS)
 
    for e in event.get():
        if e.type == QUIT:
            run = False
 
        if e.type == KEYDOWN:
            if e.key == K_ESCAPE:  
                game = False
                quit()
                sys.exit()