import tkinter as tk

def click_button(value):
    current = enter.get()
    enter.delete(0, tk.END)
    enter.insert(0, current + value)

def clear():
    enter.delete(0, tk.END)

def calculate():
    try:
        result = eval(enter.get())
        enter.delete(0,tk.END)
        enter.delete(0, tk.END)
        enter.insert(0, str(result))
    except:
        enter.delete(0, tk.END)
        enter.insert(0, 'Error')


app_window = tk.Tk()
app_window.title('Simple Calculator')

enter = tk.Entry(app_window, width = 20, font= ('Arial', 20), borderwidth= 3, relief='ridge')
enter.grid(row=0, column=0, columnspan=4, pady=10)

buttons = [
    '7','8','9','/',
    '4','5','6','*',
    '1','2','3','-',
    '0','.','=','+'
]

row = 1
col = 0

for button in buttons:
    if button == '=':
        tk.Button(app_window,
                  text=button,
                  width=5, height=2,
                  font=('Arial', 15),
                  command=calculate).grid(row=row, column= col)
    else:
        tk.Button(app_window,
                  text=button,
                  width=5, height=2,
                  font=('Arial', 15),
                  command=lambda b=button: click_button(b)).grid(row=row, column=col)
    col += 1
    if col > 3:
        col = 0
        row += 1

tk.Button(app_window, text = 'C',
          width=22, height=2, font=('Arial', 15),
          command=clear).grid(row=row, column=0, columnspan=4, pady=10)

app_window.mainloop()