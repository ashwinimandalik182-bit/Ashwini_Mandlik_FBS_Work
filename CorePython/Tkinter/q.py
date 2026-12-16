import tkinter as t  
root=t.Tk()
root.title("Thise is my first GUI")
root.geometry("800x400")
lb1=t.Label(root,text="First App",bg="Pink",fg="Red",font=("Comic Sans MS",18))
t.Label(root,text="Top",bg="Pink",fg="Red",font=("Comic Sans MS",25)).pack(side="top")
t.Label(root,text="Bottom",bg="Pink",fg="Red",font=("Comic Sans MS",25)).pack(side="bottom")
t.Label(root,text="Left",bg="Pink",fg="Red",font=("Comic Sans MS",25)).pack(side="left")
t.Label(root,text="Right",bg="Pink",fg="Red",font=("Comic Sans MS",25)).pack(side="right")



lb1.pack()
root.mainloop()