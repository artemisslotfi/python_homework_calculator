from tkinter import *
from tkinter import ttk
from tkinter import messagebox

window= Tk()
window.geometry("280x280")
window.title("Calculator")
window.resizable(False,False)
window.configure(background="lightslategray")

def enter_function(event):
    event.widget.config(background="lightyellow")

def leave_function(event):
    event.widget.config(background="aliceblue")

numbers=IntVar()
Entry(window, textvariable=numbers,width=12,font=("Arial",30)).place(x=5,y=5)

num=Button(window,text="7",width=5,height=2,bg="aliceblue",command=lambda: numbers.set(7))
num.place(x=5,y=60)
num.bind("<Enter>", enter_function)
num.bind("<Leave>", leave_function)

num1=Button(window,text="8",width=5,height=2,bg="aliceblue",command=lambda: numbers.set(8))
num1.place(x=60,y=60)
num1.bind("<Enter>", enter_function)
num1.bind("<Leave>", leave_function)

num2=Button(window,text="9",width=5,height=2,bg="aliceblue",command=lambda: numbers.set(9))
num2.place(x=115,y=60)
num2.bind("<Enter>", enter_function)
num2.bind("<Leave>", leave_function)

num3=Button(window,text="/",width=5,height=2,bg="aliceblue",command=lambda: numbers.set("/"))
num3.place(x=170,y=60)
num3.bind("<Enter>", enter_function)
num3.bind("<Leave>", leave_function)

num4=Button(window,text="%",width=5,height=2,bg="aliceblue",command=lambda: numbers.set("%"))
num4.place(x=226,y=60)
num4.bind("<Enter>", enter_function)
num4.bind("<Leave>", leave_function)

num5=Button(window,text="4",width=5,height=2,bg="aliceblue",command=lambda: numbers.set(4))
num5.place(x=5,y=115)
num5.bind("<Enter>", enter_function)
num5.bind("<Leave>", leave_function)

num6=Button(window,text="5",width=5,height=2,bg="aliceblue",command=lambda: numbers.set(5))
num6.place(x=60,y=115)
num6.bind("<Enter>", enter_function)
num6.bind("<Leave>", leave_function)

num7=Button(window,text="6",width=5,height=2,bg="aliceblue",command=lambda: numbers.set(6))
num7.place(x=115,y=115)
num7.bind("<Enter>", enter_function)
num7.bind("<Leave>", leave_function)

num8=Button(window,text="*",width=5,height=2,bg="aliceblue",command=lambda: numbers.set("*"))
num8.place(x=170,y=115)
num8.bind("<Enter>", enter_function)
num8.bind("<Leave>", leave_function)

num9=Button(window,text="1/x",width=5,height=2,bg="aliceblue",command=lambda: numbers.set("1/x"))
num9.place(x=226,y=115)
num9.bind("<Enter>", enter_function)
num9.bind("<Leave>", leave_function)

num10=Button(window,text="1",width=5,height=2,bg="aliceblue",command=lambda: numbers.set(1))
num10.place(x=5,y=170)
num10.bind("<Enter>", enter_function)
num10.bind("<Leave>", leave_function)

num11=Button(window,text="2",width=5,height=2,bg="aliceblue",command=lambda: numbers.set(2))
num11.place(x=60,y=170)
num11.bind("<Enter>", enter_function)
num11.bind("<Leave>", leave_function)

num12=Button(window,text="3",width=5,height=2,bg="aliceblue",command=lambda: numbers.set(3))
num12.place(x=115,y=170)
num12.bind("<Enter>", enter_function)
num12.bind("<Leave>", leave_function)

num13=Button(window,text="-",width=5,height=2,bg="aliceblue",command=lambda: numbers.set("-"))
num13.place(x=170,y=170)
num13.bind("<Enter>", enter_function)
num13.bind("<Leave>", leave_function)

num14=Button(window,text="=",width=5,height=6,bg="aliceblue",command=lambda: numbers.set("="))
num14.place(x=226,y=170)
num14.bind("<Enter>", enter_function)
num14.bind("<Leave>", leave_function)

num15=Button(window,text="0",width=13,height=2,bg="aliceblue",command=lambda: numbers.set(0))
num15.place(x=5,y=226)
num15.bind("<Enter>", enter_function)
num15.bind("<Leave>", leave_function)

num16=Button(window,text=".",width=5,height=2,bg="aliceblue",command=lambda: numbers.set("."))
num16.place(x=115,y=226)
num16.bind("<Enter>", enter_function)
num16.bind("<Leave>", leave_function)

num17=Button(window,text="+",width=5,height=2,bg="aliceblue",command=lambda: numbers.set("+"))
num17.place(x=170,y=226)
num17.bind("<Enter>", enter_function)
num17.bind("<Leave>", leave_function)

window.mainloop()