from pygame import *


FPS = 60
window = display.set_mode((700,500))
display.set_caption('pygame window')
background = transform.scale(image.load('window.png'),(700,500))
clock = time.Clock()
font.init()
my_font = font.Font(None, 36)

class GameSprite(sprite.Sprite):
    def __init__(self, player_im, player_x, player_y, width, height, player_speed):
        super().__init__()
        self.image = transform.scale(image.load(player_im),(width, height))
        self.speed = player_speed
        self.rect = self.image.get_rect()
        self.rect.x = player_x
        self.rect.y = player_y
        self.width = width
        self.height = height

    def reset(self):
        window.blit(self.image,(self.rect.x, self.rect.y))

class Player(GameSprite):
    def update(self):
        keys = key.get_pressed()
        if  self.rect.y < 500 - self.height and keys[K_DOWN]:
            self.rect.y += self.speed
        if self.rect.y > 0 and keys[K_UP]:
            self.rect.y -= self.speed

class Player_2(GameSprite):
    def update(self):
        keys = key.get_pressed()
        if self.rect.y < 500 - self.height and keys[K_s]:
            self.rect.y += self.speed
        if self.rect.y > 0 and keys[K_w] :
                    self.rect.y -= self.speed

class Ball(GameSprite):
    def __init__(self, player_im, player_x, player_y, width, height, player_speed):
        super().__init__(player_im, player_x, player_y, width, height, player_speed)
        self.speed_x = player_speed
        self.speed_y = player_speed
    def update(self):
        global misses
        self.rect.x += self.speed_x
        self.rect.y += self.speed_y
        if self.rect.x <= 0 or self.rect.x >= 700 - self.width:
                misses += 1
                self.rect.x = 300
                self.rect.y = 250

        if self.rect.y <= 0 or self.rect.y >= 500 - self.height:
            self.speed_y *= -1


player_1 = Player('platform.png', 50, 20, 20, 100, 5)
player_2 = Player_2('platform.png', 650, 400, 20, 100,5)
ball = Ball('ballball.png', 300, 250, 40, 40, 4)

misses = 0
hits = 0


game = True
finish = False


while game:
    for e in event.get():
        if e.type == QUIT:
            game = False

    if not finish:
        window.blit(background, (0, 0))
        player_1.update()
        player_1.reset()

        player_2.update()
        player_2.reset()

        ball.update()
        ball.reset()


        
        if sprite.collide_rect(player_1, ball) or sprite.collide_rect(player_2, ball):
            ball.speed_x *= -1
            ball.speed_y *= -1
            hits +=1

        

        miss_text = my_font.render('Пропущено:' + str(misses), True, (0, 0, 255))
        window.blit(miss_text,(20, 20))

        hit_text = my_font.render('Отбито:' + str(hits), True, (0, 0, 255))
        window.blit(hit_text,(550, 20))
        

    display.update()
    clock.tick(FPS)
