import tkinter as tk

root = tk.Tk()
root.title("키보드로 숫자 누르면 나타나게 하기")
#버튼 만들기 class 생성
class button:
    def __init__(self, _text, _padx, _pady, _row, _column, _width=2, _height=2):
        self.text = _text
        self.padx = _padx
        self.pady = _pady
        self.row = _row
        self.column = _column
        self.width = _width
        self.height = _height

    def maker(self):
        btn = tk.Button(root, text=self.text, padx=self.padx, pady=self.pady, width=self.width, height= self.height)
        btn.grid(row=self.row, column=self.column)

#입력창 만들기
entry = tk.Entry(root)
entry.grid(row=0, column=0, columnspan=3)

botton_type =[
    "1", "2", "3",
    "4", "5", "6",
    "7", "8", "9",
    "_", "0", "-"
]

#버튼 생성하기
for i in range(len(botton_type)):
    
    row_ = i//3 + 1
    col_ = i%3
    
    btn_= button(botton_type[i], 5, 5, row_, col_)
    btn_.maker()

root.mainloop()