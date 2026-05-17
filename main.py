import pygame

pygame.init()

window_width = 500
window_height = 500
window = pygame.display.set_mode((window_width, window_height))

background = (138, 82, 0)
window.fill(background)


class Area():
  def __init__(self, x=0, y=0, width=10, height=10, color=None):
      self.rect = pygame.Rect(x, y, width, height) #segiempat
      self.fill_color = color
  def color(self, new_color):
      self.fill_color = new_color
  def fill(self):
      pygame.draw.rect(window, self.fill_color, self.rect)
  def outline(self, frame_color, thickness): #garis luar segiempat yang sudah ada
      pygame.draw.rect(window, frame_color, self.rect, thickness)  
  def collidepoint(self, x, y):
      return self.rect.collidepoint(x, y)      

class Label(Area):
  def set_text(self, text, fsize=12, text_color=(72, 59, 249)):
      self.image = pygame.font.SysFont('arial', fsize).render(text, True, text_color)
  def draw(self, shift_x=0, shift_y=0):
      self.fill()
      window.blit(self.image, (self.rect.x + shift_x, self.rect.y + shift_y))

class Picture(Area):
    def __init__(self, filename, x, y, width, height):
        super().__init__(x, y, width, height, background)
        self.image = pygame.image.load(filename)

    def draw(self):
        window.blit(self.image, (self.rect.x, self.rect.y))

racket_x = 250
racket_y = 300
player_speed = 3
player = Picture("assets\platform.png", racket_x, racket_y, 120, 30)
ball = Picture("assets\ball.png", 250, 250, 50, 50)

row_count = 9
line_count = 3

start_x = 5
start_y = 5

enemy_list = []

for i in range(line_count):
    x = start_x + 27.5 * i
    y = start_y + 55 * i

    for j in range(row_count):
        enemy = Picture("assets\enemy.png", x, y, 50, 50)
        enemy_list.append(enemy)
        x += 55

    row_count -= 1
        

move_right = False
move_left = False

ball_speed_x = 3
ball_speed_y = 3

clock = pygame.time.Clock()

while True:

    player.fill()
    ball.fill()

    for e in enemy_list:
        e.fill()
        e.draw()

        if e.rect.colliderect(ball.rect):
            ball_speed_y *= -1
            enemy_list.remove(e)
            e.fill()

    for e in pygame.event.get():
        if e.type == pygame.KEYDOWN:
            if e.key == pygame.K_d or e.key == pygame.K_RIGHT:
                move_right = True
            if e.key == pygame.K_a or e.key == pygame.K_LEFT:
                move_left = True

        if e.type == pygame.KEYUP:
            if e.key == pygame.K_d or e.key == pygame.K_RIGHT:
                move_right = False
            if e.key == pygame.K_a or e.key == pygame.K_LEFT:
                move_left = False
            

    if move_right and player.rect.x < window_width - 100:
        player.rect.x += player_speed

    if move_left and player.rect.x > 0:
        player.rect.x -= player_speed

    ball.rect.x += ball_speed_x
    ball.rect.y += ball_speed_y

    if player.rect.colliderect(ball.rect) or ball.rect.y <= 0:
        ball_speed_y *= -1

    if ball.rect.x <= 0 or ball.rect.x >= window_width - 50:
        ball_speed_x *= -1



    player.draw()
    ball.draw()

    if len(enemy_list) <= 0:
        win_text = Label(0, 0, 0, 0, background)
        win_text.set_text("KAMU MENANG!!", 50, (0, 255, 0))
        win_text.draw(window_width/3, window_height/3)
        pygame.display.update()
        break

    if (player.rect.y + 20) < ball.rect.y:
        lose_text = Label(0, 0, 0, 0, background)
        lose_text.set_text("KAMU KALAH!!", 50, (255, 0, 0))
        lose_text.draw(window_width/3, window_height/3)
        pygame.display.update()
        break


    pygame.display.update()
    clock.tick(40)