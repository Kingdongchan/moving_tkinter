import tkinter as tk

root = tk.Tk()
root.title("움직이게 하기")

cavas = tk.Canvas(root, width=800, height=600, bg="black")
cavas.pack()

reat = cavas.create_rectangle(50,50,100,100,fill="blue")

root.mainloop()