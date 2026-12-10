import curses
from random import randint


def main(stdscr):
    # Set up the game window
    curses.curs_set(0)
    stdscr.nodelay(1)
    stdscr.timeout(150)
    stdscr.keypad(True)

    height, width = stdscr.getmaxyx()
    if height < 10 or width < 20:
        stdscr.addstr(0, 0, "Please make the terminal at least 20 columns x 10 rows.")
        stdscr.nodelay(0)
        stdscr.getch()
        return

    # Snake is stored as a list of (y, x) positions
    snake = [(height // 2, width // 2),
             (height // 2, width // 2 - 1),
             (height // 2, width // 2 - 2)]
    direction = curses.KEY_RIGHT
    score = 0

    def new_food():
        while True:
            position = (randint(1, height - 2), randint(1, width - 2))
            if position not in snake:
                return position

    food = new_food()

    while True:
        stdscr.clear()
        stdscr.border(0)
        stdscr.addstr(0, 2, f" Score: {score} ")
        stdscr.addch(food[0], food[1], '#')
        for y, x in snake:
            stdscr.addch(y, x, 'O')

        stdscr.refresh()

        key = stdscr.getch()
        if key != -1:
            # Do not allow the snake to reverse directly into itself
            if key == curses.KEY_UP and direction != curses.KEY_DOWN:
                direction = key
            elif key == curses.KEY_DOWN and direction != curses.KEY_UP:
                direction = key
            elif key == curses.KEY_LEFT and direction != curses.KEY_RIGHT:
                direction = key
            elif key == curses.KEY_RIGHT and direction != curses.KEY_LEFT:
                direction = key
            elif key in (ord('q'), ord('Q')):
                break

        head_y, head_x = snake[0]
        if direction == curses.KEY_UP:
            head_y -= 1
        elif direction == curses.KEY_DOWN:
            head_y += 1
        elif direction == curses.KEY_LEFT:
            head_x -= 1
        elif direction == curses.KEY_RIGHT:
            head_x += 1

        new_head = (head_y, head_x)

        # End the game if the snake hits a wall or itself
        if (head_y <= 0 or head_y >= height - 1 or
                head_x <= 0 or head_x >= width - 1 or
                new_head in snake):
            break

        snake.insert(0, new_head)

        if new_head == food:
            score += 1
            food = new_food()
        else:
            snake.pop()

    stdscr.nodelay(0)
    stdscr.clear()
    stdscr.addstr(height // 2, max(1, width // 2 - 5), "GAME OVER")
    message = f"Final score: {score} - Press any key to exit"
    stdscr.addstr(height // 2 + 1, max(1, (width - len(message)) // 2), message)
    stdscr.refresh()
    stdscr.getch()


if __name__ == "__main__":
    curses.wrapper(main)
