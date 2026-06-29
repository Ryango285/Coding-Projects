import pygame
from os.path import join
from random import randint, uniform

#classes:

class Player(pygame.sprite.Sprite):
    def __init__(self, groups):
        super().__init__(groups)
        self.image = pygame.image.load(join('assets', 'images', 'player.png')).convert_alpha()
        self.rect = self.image.get_frect(center = (WINDOW_WIDTH/2, WINDOW_HEIGHT/2))
        self.direction = pygame.Vector2()
        self.speed = 450
        
        self.can_boost = True
        self.boost_time = 0
        self.boost_cd = 5000
        self.can_shoot = True
        self.laser_shoot_time = 0
        self.laser_cd = 400

        self.mask = pygame.mask.from_surface(self.image)
        self.mask_surface = self.mask.to_surface()
        self.mask_surface.set_colorkey((0,0,0))

    def laser_timer(self):
        if not self.can_shoot:
            current_time = pygame.time.get_ticks()
            if current_time - self.laser_shoot_time >= self.laser_cd:
                self.can_shoot = True  

    def boost_timer(self):
        if not self.can_boost:
            current_time = pygame.time.get_ticks()
            if current_time - self.boost_time >= self.boost_cd / 2:
                self.speed = 450
                self.image = pygame.image.load(join('assets', 'images', 'player.png')).convert_alpha()  
            if current_time - self.boost_time >= self.boost_cd:
                self.can_boost = True
                

    def update(self, dt):
        keys = pygame.key.get_pressed()
        self.direction.x = int(keys[pygame.K_d]) - int(keys[pygame.K_a])
        self.direction.y = int(keys[pygame.K_s]) - int(keys[pygame.K_w])
        self.direction = self.direction.normalize() if self.direction else self.direction
        self.rect.center += self.direction * self.speed * dt
        recent_keys = pygame.key.get_just_pressed()

        if recent_keys[pygame.K_SPACE] and self.can_shoot:
            Laser(laser_surf, self.rect.midtop, (all_sprites, laser_sprites))
            self.can_shoot = False
            self.laser_shoot_time = pygame.time.get_ticks()
            laser_sound.play()

        if recent_keys[pygame.K_LSHIFT] and self.can_boost:
            self.image = self.mask_surface
            self.speed = 800
            self.boost_time = pygame.time.get_ticks()
            self.can_boost = False

        self.laser_timer()
        self.boost_timer()

class Star(pygame.sprite.Sprite):
    def __init__(self, groups, surf):
        super().__init__(groups)
        self.image = surf
        self.rect = self.image.get_frect(center = (randint(0, WINDOW_WIDTH), randint(0, WINDOW_HEIGHT)))

class Laser(pygame.sprite.Sprite):
    def __init__(self, surf, pos, groups):
        super().__init__(groups)
        self.image = surf
        self.rect = self.image.get_frect(midbottom = pos)

    def update(self, dt):
        self.rect.centery -= 400 * dt
        if self.rect.bottom < 0:
            self.kill()

class Meteor(pygame.sprite.Sprite):
    def __init__(self, surf, pos, groups):
        super().__init__(groups)
        self.original_image = surf
        self.image = surf
        self.rect = self.image.get_frect(center = pos)
        self.direction = pygame.Vector2(uniform(-0.5, 0.5), 1)
        self.speed = randint(300, 500)
        self.negation = randint(0, 1)
        self.rotation_speed = randint(20, 50)
        if self.negation == 1: self.rotation_speed *= -1
        self.rotation = 0

    def update(self, dt):
        self.rect.center += self.direction * self.speed * dt
        if self.rect.top > WINDOW_HEIGHT:
            self.kill()
        self.rotation += self.rotation_speed * dt
        self.image = pygame.transform.rotozoom(self.original_image, self.rotation, 1)
        self.rect = self.image.get_frect(center = self.rect.center)

class Explosion(pygame.sprite.Sprite):
    def __init__(self, frames, pos, groups):
        super().__init__(groups)
        self.frames = frames
        self.frame_index = 0
        self.image = self.frames[self.frame_index]
        self.rect = self.image.get_frect(center = pos)
        explosion_sound.play()

    def update(self, dt):
        self.frame_index += 20 * dt
        if self.frame_index < len(self.frames):
            self.image = self.frames[int(self.frame_index) % len(self.frames)]
        else:
            self.kill()
    
        

def display_score():
    current_time = pygame.time.get_ticks() // 10 - 75
    text_surface = font.render(str(current_time), True, (235,235,235))
    text_rect = text_surface.get_frect(midbottom = (WINDOW_WIDTH/2, WINDOW_HEIGHT - 50))
    screen.blit(text_surface, text_rect)
    pygame.draw.rect(screen, (235,235,235), text_rect.inflate(15, 12).move(0, -5), 5, 10)


def collisions():
    global running
    if pygame.sprite.spritecollide(player, meteor_sprites, False, pygame.sprite.collide_mask):
        running = False

    for laser in laser_sprites:
        if pygame.sprite.spritecollide(laser, meteor_sprites, True, pygame.sprite.collide_mask):
            laser.kill()
            Explosion(explosion_frames, laser.rect.midtop, all_sprites)

# setup stuff
pygame.init()
WINDOW_WIDTH, WINDOW_HEIGHT = 1280, 720
screen = pygame.display.set_mode((WINDOW_WIDTH, WINDOW_HEIGHT))
pygame.display.set_caption('Spaceship Game')
running = True
clock = pygame.Clock()

# imports:
meteor_surf = pygame.image.load(join('assets', 'images', 'meteor.png')).convert_alpha()
laser_surf = pygame.image.load(join('assets', 'images', 'laser.png')).convert_alpha()
star_surf = pygame.image.load(join('assets', 'images', 'star.png')).convert_alpha()
font = pygame.font.Font(join('assets', 'Oxanium-Bold.ttf'), 40)
explosion_frames = [pygame.image.load(join('assets', 'images', 'explosion', f'{i}.png')).convert_alpha() for i in range(21)]
game_music = pygame.mixer.Sound(join('assets', 'audio', 'game_music.wav'))
game_music.set_volume(0.4)
game_music.play(loops=-1)
laser_sound = pygame.mixer.Sound(join('assets', 'audio', 'laser.wav'))
explosion_sound = pygame.mixer.Sound(join('assets', 'audio', 'explosion.wav'))

# sprites:
all_sprites = pygame.sprite.Group()
meteor_sprites = pygame.sprite.Group()
laser_sprites = pygame.sprite.Group()
for i in range(40):
    Star(all_sprites, star_surf)
player = Player(all_sprites)
           
# meteors:
meteor_event = pygame.event.custom_type()
pygame.time.set_timer(meteor_event, 350)

while running:
    dt = clock.tick() / 1000

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        if event.type == meteor_event:
            x, y = randint(0, WINDOW_WIDTH), 0
            Meteor(meteor_surf, (x, y), (all_sprites, meteor_sprites))

    
    all_sprites.update(dt)
    collisions()
    screen.fill('#3a2e3f')
    all_sprites.draw(screen)
    display_score()
    


    pygame.display.update()

pygame.quit()

#timestamp: 3:45:25