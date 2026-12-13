import pygame
import random
import sys

pygame.init()

# ---------------------------------------------------------------- settings
WIDTH, HEIGHT = 800, 600
FPS = 60

WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
RED = (220, 30, 30)
BLUE = (0, 0, 255)
GOLD = (255, 200, 0)
DARK = (40, 40, 40)

CART_WIDTH = 120      # cart image width in pixels
ITEM_SIZE = 40        # size of every falling item in pixels
START_LIVES = 3
POINTS_PER_LEVEL = 10  # level goes up every 10 points

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Catch the Fruit")
clock = pygame.time.Clock()
font = pygame.font.Font(None, 36)

# ---------------------------------------------------------------- sounds
catch_sound = miss_sound = None
try:
    catch_sound = pygame.mixer.Sound("Sounds/catch.mp3")
    miss_sound = pygame.mixer.Sound("Sounds/miss.mp3")
    pygame.mixer.music.load("Sounds/music.mp3")
    pygame.mixer.music.play(-1)
except (pygame.error, FileNotFoundError) as e:
    print(f"Error loading sound: {e}")


def play(sound):
    if sound:
        sound.play()


# ---------------------------------------------------------------- images
def load_image(filename, width, fallback):
    """Load an image scaled to `width` (keeps aspect ratio).
    If the file is missing, use the fallback surface instead."""
    try:
        img = pygame.image.load(filename).convert_alpha()
        scale = width / img.get_width()
        return pygame.transform.smoothscale(
            img, (width, int(img.get_height() * scale))
        )
    except (pygame.error, FileNotFoundError):
        print(f"{filename} not found - using a drawn shape instead")
        return fallback


def make_cart_fallback():
    s = pygame.Surface((CART_WIDTH, 20))
    s.fill(BLUE)
    return s


def make_apple_fallback():
    s = pygame.Surface((ITEM_SIZE, ITEM_SIZE), pygame.SRCALPHA)
    pygame.draw.circle(s, RED, (ITEM_SIZE // 2, ITEM_SIZE // 2), ITEM_SIZE // 2)
    return s


def make_bomb_fallback():
    s = pygame.Surface((ITEM_SIZE, ITEM_SIZE), pygame.SRCALPHA)
    pygame.draw.circle(s, DARK, (ITEM_SIZE // 2, ITEM_SIZE // 2 + 4), ITEM_SIZE // 2 - 4)
    pygame.draw.line(s, (200, 120, 0), (ITEM_SIZE // 2, 6), (ITEM_SIZE // 2 + 8, 0), 3)
    return s


def make_gold_fallback():
    s = pygame.Surface((ITEM_SIZE, ITEM_SIZE), pygame.SRCALPHA)
    pygame.draw.circle(s, GOLD, (ITEM_SIZE // 2, ITEM_SIZE // 2), ITEM_SIZE // 2)
    pygame.draw.circle(s, (180, 130, 0), (ITEM_SIZE // 2, ITEM_SIZE // 2), ITEM_SIZE // 2, 3)
    return s


cart_img = load_image("Images/carts.png", CART_WIDTH, make_cart_fallback())
ITEM_IMAGES = {
    "apple": load_image("Images/apple.png", ITEM_SIZE, make_apple_fallback()),
    "bomb": load_image("Images/bomb.png", ITEM_SIZE, make_bomb_fallback()),
    "gold": load_image("Images/gold.png", ITEM_SIZE, make_gold_fallback()),
}

# ---------------------------------------------------------------- classes
class Cart:
    def __init__(self):
        self.image = cart_img
        self.rect = self.image.get_rect()
        self.speed = 10
        self.reset()

    def reset(self):
        self.rect.midbottom = (WIDTH // 2, HEIGHT - 10)

    def update(self, keys):
        if (keys[pygame.K_LEFT] or keys[pygame.K_a]) and self.rect.left > 0:
            self.rect.x -= self.speed
        if (keys[pygame.K_RIGHT] or keys[pygame.K_d]) and self.rect.right < WIDTH:
            self.rect.x += self.speed

    def draw(self, surface):
        surface.blit(self.image, self.rect)


class Item:
    """A falling object: 'apple' (+1), 'gold' (+5 bonus) or 'bomb' (-1 life)."""

    def __init__(self, kind, speed):
        self.kind = kind
        self.image = ITEM_IMAGES[kind]
        self.rect = self.image.get_rect()
        self.rect.centerx = random.randint(ITEM_SIZE, WIDTH - ITEM_SIZE)
        self.rect.bottom = 0
        self.y = float(self.rect.y)
        self.speed = speed

    def update(self):
        self.y += self.speed
        self.rect.y = int(self.y)

    def off_screen(self):
        return self.rect.top > HEIGHT

    def draw(self, surface):
        surface.blit(self.image, self.rect)


# ---------------------------------------------------------------- game state
cart = Cart()
items = []
score = lives = level = 0
spawn_timer = 0
game_over = False


def reset_game():
    global items, score, lives, level, spawn_timer, game_over
    cart.reset()
    items = []
    score = 0
    lives = START_LIVES
    level = 1
    spawn_timer = 0
    game_over = False


def spawn_interval():
    """Milliseconds between spawns - shrinks as the level rises."""
    return max(350, 1200 - level * 90)


def max_items():
    """How many items may be on screen at once."""
    return min(2 + level, 8)


def pick_kind():
    bomb_chance = min(0.15 + 0.02 * level, 0.35)
    gold_chance = 0.08
    r = random.random()
    if r < bomb_chance:
        return "bomb"
    if r < bomb_chance + gold_chance:
        return "gold"
    return "apple"


def spawn_item():
    speed = 3 + level * 0.6 + random.uniform(0, 2)
    items.append(Item(pick_kind(), speed))


def lose_life():
    global lives, game_over
    lives -= 1
    if lives <= 0:
        lives = 0
        game_over = True
    else:
        play(miss_sound)


def update_game(dt):
    global score, level, spawn_timer

    cart.update(pygame.key.get_pressed())

    # spawn new items
    spawn_timer += dt
    if spawn_timer >= spawn_interval() and len(items) < max_items():
        spawn_timer = 0
        spawn_item()

    # move items and handle catches / misses
    for item in items[:]:
        item.update()

        if item.rect.colliderect(cart.rect):
            items.remove(item)
            if item.kind == "apple":
                score += 1
                play(catch_sound)
            elif item.kind == "gold":
                score += 5
                play(catch_sound)
            else:  # bomb
                lose_life()
        elif item.off_screen():
            items.remove(item)
            if item.kind == "apple":  # missing a fruit costs a life
                lose_life()
            # missing a bomb or gold item costs nothing

        if game_over:
            return

    level = score // POINTS_PER_LEVEL + 1


def draw_game():
    screen.fill(WHITE)
    for item in items:
        item.draw(screen)
    cart.draw(screen)

    screen.blit(font.render(f"Score: {score}", True, BLACK), (10, 10))
    screen.blit(font.render(f"Level: {level}", True, BLACK), (WIDTH // 2 - 50, 10))
    screen.blit(font.render(f"Lives: {lives}", True, BLACK), (WIDTH - 150, 10))

    if game_over:
        msg = font.render(
            f"Game Over! Final Score: {score}. Press R to Restart", True, BLACK
        )
        screen.blit(msg, msg.get_rect(center=(WIDTH // 2, HEIGHT // 2)))


def main():
    reset_game()
    while True:
        dt = clock.tick(FPS)  # milliseconds since last frame

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            if event.type == pygame.KEYDOWN and event.key == pygame.K_r and game_over:
                reset_game()

        if not game_over:
            update_game(dt)

        draw_game()
        pygame.display.flip()


if __name__ == "__main__":
    main()