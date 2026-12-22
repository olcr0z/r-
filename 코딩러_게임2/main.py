import random

import pygame

pygame.init() #pygame 초기화

#윈도우 창 초기화
screen = pygame.display.set_mode((1280, 720))

#### 게임 에셋 로드

### 이미지 로드

sprite = pygame.image.load("GD.png")

bg = pygame.image.load("background.webp")
bg = pygame.transform.scale(bg, (screen.width, screen.height))

gameover_bg = pygame.image.load("gameover_bg.png")

bullet_image = pygame.image.load("bullet.png")

### 이미지 로드 끝

### 폰트 로딩

### 게임 에셋 로등 끝

restart_btn_image = pygame.image.load("다시시작.png")

font = pygame.font.SysFont("Arial", 60)


class Bullet:
    def __init__(self, y):
        self.x = screen.width
        self.y = y


x = 0
"""플레이어의 x좌표"""

y = 0
"""플레이어의 y좌표"""

bullets = []

game_time = 0
survive_time = 0

next_bullet_spawn = 0

died = False
"""플레이어 죽음 여부"""

while True:
    #이벤트 처리
    for event in pygame.event.get():
        if event.type == pygame.QUIT: # 게임을 종료하면
            pygame.quit() # pygame 종료
            quit() # python 종료

    delta_time = pygame.time.delay(16) # 16 밀리로 동안 기다리기
    game_time += delta_time # 현재 게임 실행 시간 갱신
    print(game_time)

    ### 플레이어 움직임

    pressed_keys =  pygame.key.get_pressed()

    if pressed_keys[pygame.K_LEFT] or pressed_keys[pygame.K_a]:
        x -= 5

    if pressed_keys[pygame.K_RIGHT] or pressed_keys[pygame.K_d]: 
        x += 5

    if pressed_keys[pygame.K_UP] or pressed_keys[pygame.K_w]:
        y -= 5

    if pressed_keys[pygame.K_DOWN] or pressed_keys[pygame.K_s]:
        y += 5

    ### 플레이어 움직임 끝

    ### 화면 이탈 방지

    if x < 0:
        x = 0

    if y < 0:
        y = 0

    if y > screen.height - sprite.height:
        y = screen.height - sprite.height

    if x > screen.width - sprite.width:
        x = screen.width - sprite.width

    ### 화면 이탈 방지 끝

    # 총알 스폰
    if game_time >= next_bullet_spawn:
        next_bullet_spawn = game_time + 1000 # 1000 밀리초 마다 스폰하기
        new_bullet = Bullet(random.randint(0, screen.height)) # 총알 만들기
        bullets.append(new_bullet) #bullets 리스트에 방금 만든 총알 넣기

    # 총알 움직임
    for bullet in bullets:
        bullet.x -= 10

    # 배경 그리기
    screen.blit(bg)

    #플레이어 이미지를 x,y 좌표에 그리기
    screen.blit(sprite, (x, y))

    char_hitbox = pygame.Rect(x, y, sprite.width, sprite.height)

     # 플레이어 히트박스 그리기
     #pygame.draw.rect(screen, pygame.color.Color(255, 0, 0), char_hitbox, width=1)

    # 총알을 그리고 총알-플레이어 충돌 처리
    for bullet in bullets:
        # 총알 그리기
        screen.blit(bullet_image, (bullet.x, bullet.y))

        bullet_hitbox = pygame.Rect(
            bullet.x, bullet.y, bullet_image.width, bullet_image.height
        )

        # 총알 히트박스 그리기 
        # #pygame.draw.rect(
        #     screen,
        #     pygame.color.Color(255, 0, 0),
        #     bullet_hitbox,
        #     width=1,
        # )
        # 총알이랑 플레이어 충돌 판단
        if bullet_hitbox.colliderect(char_hitbox) and not died:
            died = True # 죽어라ㅋㅋ
            survive_time = game_time
    
    # 죽었을 때 실행하는 실행되는 코드
    if died:
        screen.blit(gameover_bg)  # 게임오버 사진을 화면 띄우는 코드

        text = str(survive_time / 1000) + " sec"

        text_label = font.render(text, True, pygame.Color(255, 255, 255))
        screen.blit(text_label, (500, 500))

        screen.blit(restart_btn_image, (500, 300))

        restart_btn_hitbox = pygame.Rect(500,300, restart_btn_image.width, restart_btn_image.height)

        # 다시시작 버튼 구현
        if pygame.mouse.get_just_pressed()[0] and restart_btn_hitbox.collidepoint(pygame.mouse.get_pos()):
            died = False 
            game_time = 0
            next_bullet_spawn = 0
            bullets.clear()
            x = 0
            y = 0

    pygame.display.update()
   