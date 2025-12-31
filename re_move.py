import tkinter as tk

root = tk.Tk()
root.title("상자 움직이게 하기")

cavas = tk.Canvas(root, width=600, height= 600, bg = "white")
cavas.pack()

object = cavas.create_rectangle(300,300,330,330, fill="black")

def move(event):
    if event.keysym == "Up":
        cavas.move(object, 0, -5)
    elif event.keysym == "Down":
        cavas.move(object, 0, 5)
    elif event.keysym == "Left":
        cavas.move(object, -5, 0)
    elif event.keysym == "Right":
        cavas.move(object, 5, 0)

root.bind("<Key>", move)

root.mainloop()