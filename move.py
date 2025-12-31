import tkinter as tk
root = tk.Tk()
root.title("움직이게 하기")

def move(event):
    if event.keysym == "Up":
        cavas.move(rect,0, -10)
    elif event.keysym == "Down":
        cavas.move(rect, 0, 10)
    elif event.keysym == "Left":
        cavas.move(rect, -10, 0)
    elif event.keysym == "Right":
        cavas.move(rect, 10, 0)

cavas = tk.Canvas(root, width=800, height=600, bg="black")
cavas.pack()

rect = cavas.create_rectangle(50,50,80,80,fill="blue")

root.bind("<Key>", move)

root.mainloop()