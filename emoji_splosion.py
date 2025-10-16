import emoji
import pygame
import random
import sys


def main():
    """
    Open a window and print a random emoji in a random location when a key is pressed. Created for the express purpose of entertaining my 3 year old.
    """

    # Find a font with "emoji" in the name, since these are much more likely to support a broader set of emojis in full color
    # Exit if such a font can't be found
    emoji_fonts = [font for font in pygame.sysfont.get_fonts() if "emoji" in font]
    if not emoji_fonts:
        print(
            "Error: This script requires a font with full emoji rendering to be installed",
            file=sys.stderr,
        )
        sys.exit(1)

    # Set up pygame to use the emoji font and a random background color
    pygame.init()
    screen = pygame.display.set_mode((1280, 720))
    screen.fill(random.choices(range(256), k=3))
    font = pygame.font.Font(
        (pygame.font.match_font(emoji_fonts[0])),
        48,
    )

    # Randomly assign each keyboard key to an emoji by iterating over all pygame key consts
    emoji_mapping = {}
    all_emoji = list(emoji.EMOJI_DATA.items())
    for attr_name in dir(pygame):
        if not attr_name.startswith("K_"):
            continue
        const_value = getattr(pygame, attr_name)
        emoji_mapping[const_value] = random.choice(all_emoji)

    width = screen.get_width()
    height = screen.get_height()

    running = True
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                # exit the game
                running = False
            elif event.type == pygame.KEYDOWN:
                # print the emoji corresponding to the pressed key at a random location on the screen
                curr_emoji = emoji_mapping.get(event.key)
                if curr_emoji is None:
                    continue

                screen.blit(
                    font.render(curr_emoji[0], True, (0, 0, 0)),
                    (
                        random.choice(range(0, width)),
                        random.choice(range(0, height)),
                    ),
                )

        pygame.display.flip()

    pygame.quit()


if __name__ == "__main__":
    main()
