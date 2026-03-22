from tkinter import Tk, Label

root = Tk()
root.title("Hello App")
root.geometry("300x100")

label = Label(root, text="Hello, UI!", font=("Arial", 16))
label.pack(pady=20)

root.mainloop()