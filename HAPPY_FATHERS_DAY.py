from tkinter import *
from tkinter import messagebox
root=Tk()
root.geometry("200x200")
def msg():
    messagebox.showwarning("HAPPY FATHERS DAY", "I WISH YOU A VERY HAPPY FATHERS DAY, ENJOY! AND CLICK THE OTHER LINK BELOW")
button = Button(root,text="Scan for presents ", command=msg)
button.place(x=40, y=80)
root.mainloop()