import random
import pygame

pygame.init()
WIDTH, HEIGHT = 600, 400
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Flappy: press Space")
clock = pygame.time.Clock()
font = pygame.font.Font(None, 40)

bird_y = 200
velocity = 0
gravity = 0.4
pipes = []        # each pipe is [x, height of the gap's top]
gap = 130
score = 0
alive = True
frame = 0

running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        if event.type == pygame.KEYDOWN and event.key == pygame.K_SPACE:
            if alive:
                velocity = -7      # flap!
            else:                  # start again
                bird_y, velocity, pipes, score, alive = 200, 0, [], 0, True

    if alive:
        velocity += gravity
        bird_y += velocity
        frame += 1
        if frame % 90 == 0:
            pipes.append([WIDTH, random.randint(50, HEIGHT - gap - 50)])
        for pipe in pipes:
            pipe[0] -= 3
        if pipes and pipes[0][0] < -60:
            pipes.pop(0)
            score += 1

    bird = pygame.Rect(100, bird_y, 30, 24)
    screen.fill((110, 195, 240))
    for x, top in pipes:
        top_pipe = pygame.Rect(x, 0, 60, top)
        bottom_pipe = pygame.Rect(x, top + gap, 60, HEIGHT)
        pygame.draw.rect(screen, (70, 180, 70), top_pipe)
        pygame.draw.rect(screen, (70, 180, 70), bottom_pipe)
        if bird.colliderect(top_pipe) or bird.colliderect(bottom_pipe):
            alive = False
    if bird.bottom > HEIGHT or bird.top < 0:
        alive = False

    pygame.draw.ellipse(screen, (255, 220, 0), bird)
    pygame.draw.circle(screen, (0, 0, 0), (bird.x + 22, bird.y + 8), 3)
    text = f"Score: {score}" if alive else "Ouch! Space to retry"
    screen.blit(font.render(text, True, (255, 255, 255)), (12, 10))
    pygame.display.flip()
    clock.tick(60)

pygame.quit()