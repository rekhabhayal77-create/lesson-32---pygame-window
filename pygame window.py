import pygame

pygame.init()

screen = pygame.display.set_mode((700, 450))
pygame.display.set_caption("Wildlife Information Display")

# Load and resize pictures (keep them in the same folder)
background = pygame.image.load("background.jpg")
background = pygame.transform.scale(background, (700, 450))

tiger = pygame.image.load("tiger.png")
tiger = pygame.transform.scale(tiger, (250, 220))

title_font = pygame.font.Font(None, 42)
font = pygame.font.Font(None, 27)

clock = pygame.time.Clock()
running = True

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    screen.blit(background, (0, 0))
    screen.blit(tiger, (35, 125))

    title = title_font.render("BENGAL TIGER", True, (255, 255, 255))
    screen.blit(title, (330, 100))

    facts = [
        "Found mainly in India.",
        "Has orange fur and black stripes.",
        "It is a strong swimmer."
    ]

    for i, fact in enumerate(facts):
        text = font.render(fact, True, (255, 255, 255))
        screen.blit(text, (330, 175 + i * 45))

    pygame.display.update()
    clock.tick(30)

pygame.quit()

