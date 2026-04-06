import turtle

a = 0
b = 0

# Initial setup 
turtle.bgcolor("purple") # Background color orange dile virus pattern ta valo dekhabe
turtle.title("POWERFUL & DANGEROUS VIRUS")
turtle.speed(0)
turtle.pencolor("skyblue") # Virus pattern er color skyblue dile valo dekhabe
turtle.penup()
turtle.goto(0, 200)
turtle.pendown()

# Virus pattern design
while True:
    turtle.forward(a)
    turtle.right(b)
    a += 3
    b += 1
    if b == 250: # Loop ke 250 times por break korbo, jate pattern ta complete hoye jai
        break

# --- Niche text add korar ongsho ---

turtle.penup()
turtle.pencolor("red") # Text er color red dile fute uthbe

# Prothom line: Title
turtle.goto(0, -250)
turtle.write("POWERFUL & DANGEROUS VIRUS", align="center", font=("Arial", 18, "bold"))

# Ditiyo line: Safety messages
turtle.pencolor("white")
turtle.goto(0, -280)
turtle.write("Stay Safe, Stay Home | Always Protect Yourself", align="center", font=("Arial", 12, "normal"))

# Tritiyo line: Awareness
turtle.goto(0, -310)
turtle.write("Don't forget to use a mask and hand sanitizer", align="center", font=("Arial", 12, "italic"))

turtle.hideturtle() # Arrow-ti lukiye fela
turtle.done()