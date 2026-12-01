
import pygame
import os
import inventory_100
import sys

pygame.init()
pygame.font.init()

# ==========================================
# WINDOW SETUP
# ==========================================

screen = pygame.display.set_mode((800, 600))
pygame.display.set_caption("Pirate Adventure")

game_font = pygame.font.Font(None, 32)
clock = pygame.time.Clock()
running = True

# ==========================================
# ASSETS SETUP
# ==========================================

image_folder = os.path.join(os.path.dirname(__file__), "images")


# ISLAND BACKGROUND
try:
    island_path = os.path.join(image_folder, "island.png")
    island_surface = pygame.image.load(island_path).convert()
    island_surface = pygame.transform.scale(island_surface, (800, 600))
except:
    island_surface = pygame.Surface((800, 600))
    island_surface.fill((30, 30, 50))


# FOREST BACKGROUND
try:
    forest_path = os.path.join(image_folder, "forest.png")
    forest_surface = pygame.image.load(forest_path).convert()
    forest_surface = pygame.transform.scale(forest_surface, (800, 600))
except:
    forest_surface = pygame.Surface((800, 600))
    forest_surface.fill((34, 139, 34))


# WILDERNESS BACKGROUND
try:
    wilderness_path = os.path.join(image_folder, "wilderness.png")

    wilderness_surface = pygame.image.load(
        wilderness_path
    ).convert()

    wilderness_surface = pygame.transform.scale(
        wilderness_surface, (800, 600)
    )

    print("Wilderness image loaded successfully!")

except Exception as e:

    print("Wilderness image failed to load:", e)

    wilderness_surface = pygame.Surface((800, 600))
    wilderness_surface.fill((20, 60, 20))


# PIRATE IMAGE
try:
    pirate_path = os.path.join(image_folder, "pirate.png")
    pirate_surface = pygame.image.load(pirate_path).convert_alpha()

except pygame.error as e:
    print("Error loading pirate image:", e)

    pirate_surface = pygame.Surface((100, 150), pygame.SRCALPHA)
    pirate_surface.fill((0, 200, 0))


player_rect = pirate_surface.get_rect()
player_rect.center = (400, 250)


# ==========================================
# GAME VARIABLES
# ==========================================

current_background = island_surface

# Main game areas:
# pirate
# forest
# wilderness

current_area = "pirate"

draw_pirate = True

text_box_rect = pygame.Rect(0, 370, 800, 230)

white_color = (255, 255, 255)
gold_color = (255, 215, 0)


# ==========================================
# PIRATE DIALOGUE
# ==========================================

dialogue_lines = [
    "WHAT ARE YOU DOING HERE SWASHBUCKLER!?!?!",
    "Whats that? You're looking for treasure?",
    "Well I guess I can let you join......",
    "BUT YOU MUST PROVE YOURSELF WORTHY.....",
    "Find me a weapon and I'll let you join our crew!"
]

choice_responses = {
    "1": [
        "THATS THE SPIRIT!",
        "Go check anywhere you can!",
        "BE QUICK!!!"
    ],

    "2": [
        "DONT YOU ARGUE AGAIN!!!!",
        "IF YOU WANT TO JOIN THEN GO FIND ME A WEAPON!!"
    ],

    "3": [
        "Not my problem.....",
        "If you want to join...then go get a weapon."
    ]
}

pirate_line_index = 0

pirate_state = "dialogue"

selected_branch = []
branch_index = 0


# ==========================================
# FOREST DIALOGUE
# ==========================================

dialogue_lines2 = [
    "You find yourself in front of a forest entrance.",
    "You have no idea whats inside...."
]

choice_responses2 = {

    "1": [
        "You decide to go in further....."
    ],

    "2": [
        "You look around the entrance.....",
        "You find a sword!",
        "(Sword goes into your equipment)"
    ],

    "2_already": [
        "You look around the entrance.....",
        "You have already picked up the sword!"
    ],

    "3": [
        "CURRENT OBJECTIVE:",
        "Find a weapon for the captain."
    ]
}

forest_line_index = 0

forest_state = "dialogue"

selected_branch2 = []
branch_index2 = 0

# Used to identify which forest choice was selected
forest_choice = ""


# ==========================================
# WILDERNESS DIALOGUE
# ==========================================

dialogue_lines3 = [
    "You have entered inside the forest.",
    "It is dark, cold and empty except for the trees.",
    "You have no idea what sort of things are here........."
]

choice_responses3 = {

    "1": [
        "You look around the wilderness",
        "there is not much to see"
    ],

    "2": [
        "You decide to turn back.",
        "You return to the forest entrance."
    ],

    "3": [
        "YOUR INVENTORY:"
    ]
}

wilderness_line_index = 0

wilderness_state = "dialogue"

selected_branch3 = []
branch_index3 = 0

wilderness_choice = ""


# ==========================================
# DRAW TEXT HELPER
# ==========================================

def draw_wrapped_text(text, x, y, max_width=740):

    words = text.split(" ")
    lines = []
    current_line = ""

    for word in words:

        test_line = current_line + word + " "

        test_surface = game_font.render(
            test_line, True, white_color
        )

        if test_surface.get_width() > max_width:

            lines.append(current_line)
            current_line = word + " "

        else:

            current_line = test_line

    if current_line:
        lines.append(current_line)

    for line in lines:

        text_surface = game_font.render(
            line, True, white_color
        )

        text_rect = text_surface.get_rect(
            center=(400, y)
        )

        screen.blit(text_surface, text_rect)

        y += 35


# ==========================================
# DRAW PIRATE SECTION
# ==========================================

def draw_pirate_dialogue():

    # PIRATE INTRODUCTION
    if pirate_state == "dialogue":

        draw_wrapped_text(
            dialogue_lines[pirate_line_index],
            30,
            470
        )

    # PIRATE CHOICES
    elif pirate_state == "choice":

        choice_lines = [
            "Select a choice (Press 1, 2, or 3):",
            "1: I can get you a weapon",
            "2: Why?",
            "3: I don't know where to get a weapon"
        ]

        for i, line in enumerate(choice_lines):

            color = gold_color if i == 0 else white_color

            text_surface = game_font.render(
                line, True, color
            )

            text_rect = text_surface.get_rect(
                topleft=(30, 390 + (i * 40))
            )

            screen.blit(text_surface, text_rect)

    # PIRATE RESPONSES
    elif pirate_state == "response":

        if branch_index < len(selected_branch):

            draw_wrapped_text(
                selected_branch[branch_index],
                30,
                470
            )


# ==========================================
# DRAW FOREST SECTION
# ==========================================

def draw_forest_dialogue():

    # FOREST INTRODUCTION
    if forest_state == "dialogue":

        draw_wrapped_text(
            dialogue_lines2[forest_line_index],
            30,
            470
        )

    # FOREST CHOICES
    elif forest_state == "choice":

        choice_lines = [
            "Select a choice (Press 1, 2, 3, or 4):",
            "1: Go in further...",
            "2: Have a look around the entrance",
            "3: Look at current objective",
            "4: Check current inventory"
        ]

        for i, line in enumerate(choice_lines):

            color = gold_color if i == 0 else white_color

            text_surface = game_font.render(
                line, True, color
            )

            text_rect = text_surface.get_rect(
                topleft=(30, 385 + (i * 38))
            )

            screen.blit(text_surface, text_rect)

    # FOREST RESPONSES
    elif forest_state == "response":

        if branch_index2 < len(selected_branch2):

            draw_wrapped_text(
                selected_branch2[branch_index2],
                30,
                470
            )

    # GOING FURTHER
    elif forest_state == "deeper":

        draw_wrapped_text(
            "You venture further into the forest...",
            30,
            470
        )


# ==========================================
# DRAW WILDERNESS SECTION
# ==========================================

def draw_wilderness_dialogue():

    # WILDERNESS INTRODUCTION
    if wilderness_state == "dialogue":

        draw_wrapped_text(
            dialogue_lines3[wilderness_line_index],
            30,
            470
        )

    # WILDERNESS CHOICES
    elif wilderness_state == "choice":

        choice_lines3 = [
            "Select a choice (Press 1, 2, or 3):",
            "1: Look around",
            "2: Turn back",
            "3: Check inventory"
        ]

        for i, line in enumerate(choice_lines3):

            color = gold_color if i == 0 else white_color

            text_surface = game_font.render(
                line, True, color
            )

            text_rect = text_surface.get_rect(
                topleft=(30, 390 + (i * 40))
            )

            screen.blit(text_surface, text_rect)

    # WILDERNESS RESPONSES
    elif wilderness_state == "response":

        if branch_index3 < len(selected_branch3):

            draw_wrapped_text(
                selected_branch3[branch_index3],
                30,
                470
            )


# ==========================================
# INVENTORY HELPER
# ==========================================

def get_inventory_dialogue():

    inventory_lines = ["YOUR INVENTORY:"]

    if inventory_100.inventory:

        for item, quantity in inventory_100.inventory.items():

            inventory_lines.append(
                f"{item}: {quantity}"
            )

    else:

        inventory_lines.append(
            "Your inventory is empty!"
        )

    return inventory_lines


# ==========================================
# MAIN GAME LOOP
# ==========================================

while running:

    for event in pygame.event.get():

        # QUIT GAME
        if event.type == pygame.QUIT:

            running = False


        # KEYBOARD INPUT
        elif event.type == pygame.KEYDOWN:


            # ==================================
            # PIRATE AREA
            # ==================================

            if current_area == "pirate":

                # PIRATE INTRODUCTION
                if pirate_state == "dialogue":

                    if event.key == pygame.K_RETURN:

                        pirate_line_index += 1

                        if pirate_line_index >= len(dialogue_lines):

                            pirate_state = "choice"


                # PIRATE CHOICES
                elif pirate_state == "choice":

                    if event.key in [
                        pygame.K_1,
                        pygame.K_2,
                        pygame.K_3,
                        pygame.K_KP1,
                        pygame.K_KP2,
                        pygame.K_KP3
                    ]:

                        choice_made = event.unicode

                        if choice_made not in ["1", "2", "3"]:

                            choice_made = pygame.key.name(
                                event.key
                            )[-1]

                        if choice_made in choice_responses:

                            selected_branch = choice_responses[
                                choice_made
                            ]

                            branch_index = 0

                            pirate_state = "response"


                # PIRATE RESPONSES
                elif pirate_state == "response":

                    if event.key == pygame.K_RETURN:

                        branch_index += 1

                        if branch_index >= len(selected_branch):

                            print("Pirate dialogue finished.")
                            print("Moving to forest...")

                            current_area = "forest"

                            current_background = forest_surface

                            draw_pirate = False

                            forest_state = "dialogue"
                            forest_line_index = 0


            # ==================================
            # FOREST AREA
            # ==================================

            elif current_area == "forest":

                # FOREST INTRODUCTION
                if forest_state == "dialogue":

                    if event.key == pygame.K_RETURN:

                        forest_line_index += 1

                        if forest_line_index >= len(dialogue_lines2):

                            forest_state = "choice"


                # FOREST CHOICES
                elif forest_state == "choice":

                    if event.key in [
                        pygame.K_1,
                        pygame.K_2,
                        pygame.K_3,
                        pygame.K_4,
                        pygame.K_KP1,
                        pygame.K_KP2,
                        pygame.K_KP3,
                        pygame.K_KP4
                    ]:

                        choice_made = event.unicode

                        if choice_made not in [
                            "1", "2", "3", "4"
                        ]:

                            choice_made = pygame.key.name(
                                event.key
                            )[-1]


                        # CHOICE 1: GO FURTHER
                        if choice_made == "1":

                            selected_branch2 = choice_responses2["1"]

                            forest_choice = "1"

                            print("Going further into the forest...")


                        # CHOICE 2: PICK UP SWORD
                        elif choice_made == "2":

                            forest_choice = "2"

                            if "Sword" not in inventory_100.inventory:

                                inventory_100.inventory["Sword"] = 1

                                selected_branch2 = choice_responses2["2"]

                                print("Sword added to inventory!")

                            else:

                                selected_branch2 = choice_responses2["2_already"]

                                print("Sword already collected!")


                        # CHOICE 3: OBJECTIVE
                        elif choice_made == "3":

                            forest_choice = "3"

                            selected_branch2 = choice_responses2["3"]

                            print(
                                "Current objective: "
                                "Find a weapon for the captain."
                            )


                        # CHOICE 4: INVENTORY
                        elif choice_made == "4":

                            forest_choice = "4"

                            selected_branch2 = get_inventory_dialogue()

                            print(
                                "Current inventory:",
                                inventory_100.inventory
                            )


                        # START RESPONSE
                        branch_index2 = 0

                        forest_state = "response"


                # FOREST RESPONSES
                elif forest_state == "response":

                    if event.key == pygame.K_RETURN:

                        branch_index2 += 1

                        if branch_index2 >= len(selected_branch2):

                            print("Forest dialogue finished.")

                            # CHOICE 1 PROGRESSES
                            if forest_choice == "1":

                                forest_state = "deeper"

                                print(
                                    "You are going further "
                                    "into the forest..."
                                )

                            # OTHER CHOICES RETURN TO MENU
                            else:

                                forest_state = "choice"

                                print(
                                    "Returning to forest choices..."
                                )


                # GOING FURTHER INTO THE FOREST
                elif forest_state == "deeper":

                    if event.key == pygame.K_RETURN:

                        print("Entering the wilderness...")

                        current_area = "wilderness"

                        current_background = wilderness_surface

                        wilderness_state = "dialogue"
                        wilderness_line_index = 0

                        selected_branch3 = []
                        branch_index3 = 0


            # ==================================
            # WILDERNESS AREA
            # ==================================

            elif current_area == "wilderness":

                # WILDERNESS INTRODUCTION
                if wilderness_state == "dialogue":

                    if event.key == pygame.K_RETURN:

                        wilderness_line_index += 1

                        if wilderness_line_index >= len(dialogue_lines3):

                            wilderness_state = "choice"


                # WILDERNESS CHOICES
                elif wilderness_state == "choice":

                    if event.key in [
                        pygame.K_1,
                        pygame.K_2,
                        pygame.K_3,
                        pygame.K_KP1,
                        pygame.K_KP2,
                        pygame.K_KP3
                    ]:

                        choice_made3 = event.unicode

                        if choice_made3 not in [
                            "1", "2", "3"
                        ]:

                            choice_made3 = pygame.key.name(
                                event.key
                            )[-1]


                        # CHOICE 1: LOOK AROUND
                        if choice_made3 == "1":

                            wilderness_choice = "1"

                            selected_branch3 = choice_responses3["1"]

                            print("Looking around the wilderness...")


                        # CHOICE 2: TURN BACK
                        elif choice_made3 == "2":

                            wilderness_choice = "2"

                            selected_branch3 = choice_responses3["2"]

                            print("Turning back...")


                        # CHOICE 3: INVENTORY
                        elif choice_made3 == "3":

                            wilderness_choice = "3"

                            selected_branch3 = get_inventory_dialogue()

                            print(
                                "Current inventory:",
                                inventory_100.inventory
                            )


                        # START RESPONSE
                        branch_index3 = 0

                        wilderness_state = "response"


                # WILDERNESS RESPONSES
                elif wilderness_state == "response":

                    if event.key == pygame.K_RETURN:

                        branch_index3 += 1

                        if branch_index3 >= len(selected_branch3):

                            print("Wilderness dialogue finished.")

                            # CHOICE 1: LOOK AROUND
                            if wilderness_choice == "1":

                                wilderness_state = "choice"

                                print(
                                    "Returning to wilderness choices..."
                                )


                            # CHOICE 2: TURN BACK
                            elif wilderness_choice == "2":

                                current_area = "forest"

                                current_background = forest_surface

                                forest_state = "choice"

                                print(
                                    "Returned to forest entrance."
                                )


                            # CHOICE 3: INVENTORY
                            elif wilderness_choice == "3":

                                wilderness_state = "choice"

                                print(
                                    "Returning to wilderness choices..."
                                )


    # ==========================================
    # RENDERING
    # ==========================================

    screen.blit(current_background, (0, 0))


    # DRAW PIRATE
    if draw_pirate and current_area == "pirate":

        screen.blit(pirate_surface, player_rect)


    # ==========================================
    # PIRATE RENDERING
    # ==========================================

    if current_area == "pirate":

        pygame.draw.rect(
            screen,
            (255, 0, 0),
            text_box_rect
        )

        draw_pirate_dialogue()


    # ==========================================
    # FOREST RENDERING
    # ==========================================

    elif current_area == "forest":

        pygame.draw.rect(
            screen,
            (255, 0, 0),
            text_box_rect
        )

        draw_forest_dialogue()


    # ==========================================
    # WILDERNESS RENDERING
    # ==========================================

    elif current_area == "wilderness":

        pygame.draw.rect(
            screen,
            (255, 0, 0),
            text_box_rect
        )

        draw_wilderness_dialogue()


    # UPDATE DISPLAY
    pygame.display.flip()

    clock.tick(60)


# ==========================================
# QUIT
# ==========================================

pygame.quit()
sys.exit()
