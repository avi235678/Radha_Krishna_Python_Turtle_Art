import turtle
import cv2
import numpy as np

# --------------------------------
# Step 1: Load Image
# --------------------------------

image = cv2.imread("radha_krishna.jpg")

if image is None:
    print("Image not found!")
    exit()

# Convert into grayscale
gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)


# --------------------------------
# Step 2: Resize Image
# --------------------------------

height, width = gray.shape

max_width = 480
max_height = 620

scale = min(
    max_width / width,
    max_height / height
)

new_width = int(width * scale)
new_height = int(height * scale)

gray = cv2.resize(
    gray,
    (new_width, new_height),
    interpolation=cv2.INTER_AREA
)


# --------------------------------
# Step 3: Convert into Black and White
# --------------------------------

ret, binary = cv2.threshold(
    gray,
    180,
    255,
    cv2.THRESH_BINARY_INV
)


# --------------------------------
# Step 4: Create Turtle Screen
# --------------------------------

screen = turtle.Screen()

screen.setup(width=900, height=850)
screen.bgcolor("white")
screen.title("Radha Krishna - Python Turtle Art")

screen.tracer(0)


# --------------------------------
# Step 5: Create Turtle
# --------------------------------

pen = turtle.Turtle()

pen.speed(0)
pen.hideturtle()
pen.color("black")
pen.pensize(1)


# --------------------------------
# Step 6: Set Center Position
# --------------------------------

start_x = -(new_width / 2)
start_y = new_height / 2

row_step = 2


# --------------------------------
# Step 7: Draw Image
# --------------------------------

for y in range(0, new_height, row_step):

    row = binary[y]

    black_pixels = np.where(row == 255)[0]

    if len(black_pixels) == 0:
        continue

    start = black_pixels[0]
    previous = black_pixels[0]

    groups = []

    for x in black_pixels[1:]:

        if x > previous + 1:

            groups.append((start, previous))

            start = x

        previous = x

    groups.append((start, previous))

    # Draw black portions

    for first, last in groups:

        x1 = start_x + first
        x2 = start_x + last

        y_position = start_y - y

        pen.penup()

        pen.goto(x1, y_position)

        pen.pendown()

        pen.goto(x2, y_position)


# --------------------------------
# Step 8: Finish Drawing
# --------------------------------

pen.penup()

screen.update()

print("Radha Krishna Drawing Completed!")

screen.mainloop()