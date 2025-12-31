import tkinter as tk

root = tk.Tk()
root.title("키보드로 숫자 누르면 나타나게 하기")
#버튼 만들기 class 생성
class button:
    def __init__(self, _text, _padx, _pady, _row, _column):
        self.text = _text
        self.padx = _padx
        self.pady = _pady
        self.row = _row
        self.column = _column

    def maker(self):
        btn = tk.Button(root, text=self.text, padx=self.padx, pady=self.pady)
        btn.grid(row=self.row, column=self.column)


root.mainloop()