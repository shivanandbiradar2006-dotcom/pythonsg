import random
import time
import turtle

WIDTH = 600
HEIGHT = 600
STEP = 20
DELAY = 0.1


def create_segment(color="lime", shape="square"):
    seg = turtle.Turtle()
    seg.speed(0)
    seg.shape(shape)
    seg.color(color)
    seg.penup()
    return seg


def main():
    screen = turtle.Screen()
    screen.title("Snake Game")
    screen.bgcolor("black")
    screen.setup(width=WIDTH, height=HEIGHT)
    screen.tracer(0)

    head = create_segment("lime")
    head.goto(0, 0)
    direction = "stop"

    food = create_segment("red", "circle")

    score = 0
    high_score = 0
    game_over = False

    pen = turtle.Turtle()
    pen.speed(0)
    pen.color("white")
    pen.penup()
    pen.hideturtle()
    pen.goto(0, HEIGHT // 2 - 40)

    segments = []

    def update_scoreboard():
        pen.clear()
        pen.write(
            f"Score: {score}   High Score: {high_score}",
            align="center",
            font=("Courier", 18, "bold"),
        )

    def place_food():
        max_x = (WIDTH // 2) - STEP
        max_y = (HEIGHT // 2) - STEP - 40
        occupied = {(head.xcor(), head.ycor())} | {
            (s.xcor(), s.ycor()) for s in segments
        }
        while True:
            x = random.randrange(-max_x, max_x + 1, STEP)
            y = random.randrange(-max_y, max_y + 1, STEP)
            if (x, y) not in occupied:
                food.goto(x, y)
                break

    def go_up():
        nonlocal direction
        if direction != "down":
            direction = "up"

    def go_down():
        nonlocal direction
        if direction != "up":
            direction = "down"

    def go_left():
        nonlocal direction
        if direction != "right":
            direction = "left"

    def go_right():
        nonlocal direction
        if direction != "left":
            direction = "right"

    def reset_game():
        nonlocal score, direction, game_over
        if not game_over:
            return
        for seg in segments:
            seg.goto(1000, 1000)
        segments.clear()
        head.goto(0, 0)
        direction = "stop"
        score = 0
        game_over = False
        place_food()
        update_scoreboard()

    screen.listen()
    screen.onkey(go_up, "Up")
    screen.onkey(go_down, "Down")
    screen.onkey(go_left, "Left")
    screen.onkey(go_right, "Right")
    screen.onkey(reset_game, "space")

    place_food()
    update_scoreboard()

    while True:
        screen.update()

        if game_over:
            pen.goto(0, 0)
            pen.write(
                "GAME OVER\nPress SPACE to restart",
                align="center",
                font=("Courier", 20, "bold"),
            )
            pen.goto(0, HEIGHT // 2 - 40)
            time.sleep(0.1)
            continue

        # Move body segments in reverse order from tail to neck
        for i in range(len(segments) - 1, 0, -1):
            x = segments[i - 1].xcor()
            y = segments[i - 1].ycor()
            segments[i].goto(x, y)

        if segments:
            segments[0].goto(head.xcor(), head.ycor())

        # Move head
        if direction == "up":
            head.sety(head.ycor() + STEP)
        elif direction == "down":
            head.sety(head.ycor() - STEP)
        elif direction == "left":
            head.setx(head.xcor() - STEP)
        elif direction == "right":
            head.setx(head.xcor() + STEP)

        # Wall collision check
        limit_x = (WIDTH // 2) - STEP
        limit_y = (HEIGHT // 2) - STEP
        if (
            abs(head.xcor()) > limit_x
            or abs(head.ycor()) > limit_y
        ):
            game_over = True
            continue

        # Food collision check
        if head.distance(food) < STEP:
            place_food()
            new_seg = create_segment("green")
            segments.append(new_seg)
            score += 10
            if score > high_score:
                high_score = score
            update_scoreboard()

        # Self collision check
        if direction != "stop":
            for seg in segments:
                if seg.distance(head) < STEP // 2:
                    game_over = True
                    break

        time.sleep(DELAY)


if __name__ == "__main__":
    main()