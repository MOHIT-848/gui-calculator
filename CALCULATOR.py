from tkinter import * # type: ignore
window = Tk()
window. geometry("630x550")
window. title("CALCULATOR")
window. config(bg="black")
# Entry
entry=Entry(window, width=40,borderwidth=2,bg="black", fg="white", font=("Arial", 20))
entry.grid(row=1, column=0, columnspan=3, padx=10, pady=20)
#functions
def click(number):
    current=entry.get()
    entry.delete(0, END)
    entry.insert(0, str(current) + str(number))
# Buttons


b1=Button(window, text="1",padx= 60, pady=30,borderwidth=5, bg="grey", fg="white",font=("Arial",12),command=lambda:click(1))
b1.place(x=10, y=100)
b2=Button(window, text="2",padx= 60, pady=30,borderwidth=5, bg="grey", fg="white",font=("Arial",12), command=lambda:click(2))
b2.place(x=160, y=100)
b3=Button(window, text="3",padx= 60, pady=30,borderwidth=5, bg="grey", fg="white",font=("Arial",12), command=lambda:click(3))
b3.place(x=310, y=100)
def add():
    n1 = entry.get()
    global math 
    math= "addition"
    global i
    i = int(n1)
    entry.delete(0, END)
    
bp=Button(window, text="+",padx= 55, pady=12,borderwidth=5, bg="light blue", fg="white",font=("Arial",25),command=add)
bp.place(x=460, y=100)
b4=Button(window, text="4",padx= 60, pady=30,borderwidth=5, bg="grey", fg="white",font=("Arial",12), command=lambda:click(4))
b4.place(x=10, y=200)
b5=Button(window, text="5",padx= 60, pady=30,borderwidth=5, bg="grey", fg="white",font=("Arial",12), command=lambda:click(5))
b5.place(x=160, y=200)
b6=Button(window, text="6",padx= 60, pady=30,borderwidth=5, bg="grey", fg="white",font=("Arial",12), command=lambda:click(6))
b6.place(x=310, y=200)
def minus():
    n1 = entry.get()
    global math 
    math= "subtraction"
    global i
    i = int(n1)
    entry.delete(0, END)
    
bm=Button(window, text="-",padx= 60, pady=12,borderwidth=5, bg="orange", fg="white",font=("Arial",25),command=minus)
bm.place(x=460, y=200)
b7=Button(window, text="7",padx= 60, pady=30,borderwidth=5, bg="grey", fg="white",font=("Arial",12), command=lambda:click(7))
b7.place(x=10, y=300)
b8=Button(window, text="8",padx= 60, pady=30,borderwidth=5, bg="grey", fg="white",font=("Arial",12), command=lambda:click(8))
b8.place(x=160, y=300)
b9=Button(window, text="9",padx= 60, pady=30,borderwidth=5, bg="grey", fg="white",font=("Arial",12), command=lambda:click(9))
b9.place(x=310, y=300)
def multiply():
    n1 = entry.get()
    global math 
    math= "multiply"
    global i
    i = int(n1)
    entry.delete(0, END)
    
bmm=Button(window, text="X",padx= 55, pady=12,borderwidth=5, bg="yellow", fg="white",font=("Arial",25),command=multiply)
bmm.place(x=460, y=300)
def equal():
    n2 = entry.get()
    entry.delete(0,END)
    if math=="addition":
        entry.insert(0,i +int(n2))  # type: ignore
    elif math=="subtraction":
        if i>= int(n2):
            entry.insert(0,i -int(n2)) # type: ignore
        else:
            entry.insert(0,int(n2) -i) # type: ignore
    elif math=="multiply":
        entry.insert(0,i *int(n2)) # pyright: ignore
    elif math=="division":
        try: 
            entry.insert(0,int(i /int(n2))) # type: ignore
        except ZeroDivisionError:
            entry.insert(0,"ERROR❌",bg="red")
            
    

be=Button(window, text="=",padx= 55, pady=12,borderwidth=5, bg="green", fg="white",font=("Arial",25),command= equal)
be.place(x=460, y=400)
b0=Button(window, text="0",padx= 60, pady=30,borderwidth=5, bg="grey", fg="white",font=("Arial",12), command=lambda:click(0))
b0.place(x=160, y=400)
def div():
    n1 = entry.get()
    global math 
    math= "division"
    global i
    i = int(n1)
    entry.delete(0, END)
    
bd=Button(window, text="÷",padx= 47, pady=12,borderwidth=5, bg="pink", fg="white",font=("Arial",25),command=div)
bd.place(x=310, y=400)
def clear():
    entry.delete(0,END)
bc=Button(window, text="clear",padx= 48, pady=30,borderwidth=5, bg="red", fg="white",font=("Arial",12),command=clear)
bc.place(x=10, y=400)
lable=Label(window, text="-@ INNOCENT_PLAYER_017", bg="black", fg="blue", font=("Arial",12))
lable.place(x=400, y=500)
#functions


window.mainloop()