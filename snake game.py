import curses
from curses import KEY_RIGHT, KEY_LEFT, KEY_UP, KEY_DOWN
from random import randint


# Initialize curses
curses.initscr()

# Create game window
win = curses.newwin(20, 60, 0, 0)
win.keypad(1)
curses.noecho()
curses.curs_set(0)
win.border(0)
win.nodelay(1)

# Initial values
key = KEY_RIGHT
score = 0

# Initial snake coordinates
snake = [
    [4, 10],
    [4, 9],
    [4, 8]
]

# Initial food position
food = [
    randint(1, 18),
    randint(1, 58)
]

# Print food
win.addch(food[0], food[1], "*")

# Game loop
while key != 27:

    # Get keyboard input
    key = win.getch()

    # Pause / Resume using Space
    if key == 32:
        while True:
            pause_key = win.getch()

            if pause_key == 32:
                break

            if pause_key == 27:
                key = 27
                break

    # Change direction
    if key == KEY_RIGHT and snake[0][1] + 1 != snake[1][1]:
        direction = KEY_RIGHT

    elif key == KEY_LEFT and snake[0][1] - 1 != snake[1][1]:
        direction = KEY_LEFT

    elif key == KEY_UP and snake[0][0] - 1 != snake[1][0]:
        direction = KEY_UP

    elif key == KEY_DOWN and snake[0][0] + 1 != snake[1][0]:
        direction = KEY_DOWN

    # Move snake
    new_head = snake[0].copy()

    if direction == KEY_RIGHT:
        new_head[1] += 1

    elif direction == KEY_LEFT:
        new_head[1] -= 1

    elif direction == KEY_UP:
        new_head[0] -= 1

    elif direction == KEY_DOWN:
        new_head[0] += 1

    # Check wall collision
    if (
        new_head[0] == 0 or
        new_head[0] == 19 or
        new_head[1] == 0 or
        new_head[1] == 59
    ):
        break

    # Check self collision
    if new_head in snake:
        break

    # Add new head
    snake.insert(0, new_head)

    # Check if food is eaten
    if snake[0] == food:

        score += 1

        # Generate new food
        food = [
            randint(1, 18),
            randint(1, 58)
        ]

        # Make sure food isn't inside snake
        while food in snake:
            food = [
                randint(1, 18),
                randint(1, 58)
            ]

        win.addch(food[0], food[1], "*")

    else:
        # Remove tail
        tail = snake.pop()

        win.addch(tail[0], tail[1], " ")

    # Draw snake
    win.addch(snake[0][0], snake[0][1], "#")

    # Draw body
    for body in snake[1:]:
        win.addch(body[0], body[1], "o")

    # Display score
    win.addstr(0, 2, " Score: " + str(score) + " ")

    # Control speed
    curses.napms(100)

# End game
curses.endwin()

print("Game Over!")
print("Your Score:", score)