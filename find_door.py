
import pygame
pygame.init()

WIDTH, HEIGHT = 800, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("던전 탈출")

# 색상
WHITE = (255, 255, 255)
GRAY = (80, 80, 80)
BLUE = (50, 100, 255)
YELLOW = (255, 255, 0)
BROWN = (150, 100, 50)

# 한글 폰트 설정 (Windows 기준)
font = pygame.font.SysFont("malgungothic", 40)

# 객체들
player = pygame.Rect(50, 50, 40, 40)
wall = pygame.Rect(300, 200, 200, 50)
key = pygame.Rect(600, 100, 30, 30)
door = pygame.Rect(700, 500, 50, 80)

# 상태 변수
has_key = False
message = "던전에서 탈출하세요!"

clock = pygame.time.Clock()
running = True

while running:
    screen.fill(GRAY)

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # 이동 처리
    keys = pygame.key.get_pressed()
    dx, dy = 0, 0
    if keys[pygame.K_LEFT]: dx = -5
    if keys[pygame.K_RIGHT]: dx = 5
    if keys[pygame.K_UP]: dy = -5
    if keys[pygame.K_DOWN]: dy = 5

    future_pos = player.move(dx, dy)
    if not future_pos.colliderect(wall):
        player = future_pos

    # 화면 밖으로 못 나가게 제한
    player.x = max(0, min(WIDTH - player.width, player.x))
    player.y = max(0, min(HEIGHT - player.height, player.y))

    # 열쇠 획득 체크
    if player.colliderect(key) and not has_key:
        has_key = True
        message = "열쇠를 획득했습니다!"

    # 문 도달 체크
    if player.colliderect(door):
        if has_key:
            message = "탈출 성공!"
            pygame.time.delay(1000)
            running = False
        else:
            message = "열쇠가 필요합니다!"

    # 그리기
    pygame.draw.rect(screen, BLUE, player)
    pygame.draw.rect(screen, WHITE, wall)
    if not has_key:
        pygame.draw.rect(screen, YELLOW, key)
    pygame.draw.rect(screen, BROWN, door)

    # 메시지 출력
    msg_surface = font.render(message, True, WHITE)
    screen.blit(msg_surface, (50, 20))

    pygame.display.update()
    clock.tick(60)

pygame.quit()
 