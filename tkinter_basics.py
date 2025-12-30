#Tkinter Module/library [ GUI ]

#Example - 1 [ Defining a Window ]
'''
import tkinter
root = tkinter.Tk() #Small Window will be created
root.geometry("400x300") #Width & Height of Window
root.title("Login Page")
root.mainloop() #Tracks the Complete Operations
'''

#Label
'''
Helps to define the text on the window
'''
#Example - 2 [ Widget ] [ Label ]
'''
import tkinter
root = tkinter.Tk() 
root.geometry("400x300") 
root.title("Login Page")
tkinter.Label(root,
         text="Welcome !"
         ).pack()
root.mainloop()
'''

#Entry
'''
Gives an input field to enter some data by the user
'''
#Example - 3 [ Widget ] [ Label + Entry ]
'''
import tkinter as tk
root = tk.Tk()
root.geometry("400x300")
root.title("Login Page")
tk.Label(root,text="Enter Email: ").pack()
tk.Entry(root).pack()
root.mainloop()
'''

#Button
'''
Provides a clickable element to the user
Helps to submit the data
'''
#Example - 4 [ Widget ] [ Label + Button ]
'''
import tkinter as tk
root = tk.Tk()
root.geometry("400x300")
root.title("Login Page")
tk.Label(root,
         text = "Click the Below button to Submit Data").pack()
tk.Button(root,text="Click me!").pack()
root.mainloop()
'''

#Combo Box
'''
Helps to define a drop down menu
'''
#Example - 5 [ Widget ] [ Label + Combo Box ]
'''
import tkinter as tk
from tkinter import ttk
root = tk.Tk()
root.title("Login Page")
root.geometry("400x300")
tk.Label(root,text="choose the Required One").pack()
cc = ttk.Combobox(root)
cc["values"] = ["IND","US","UK","PAK"]
cc.current(3)
cc.pack()
root.mainloop()
'''

#Radio Button
'''
Helps to make the user to choose the options
'''
#Example - 6 [ Widget ] [ Label + Radio Button ]
'''
import tkinter as tk
root = tk.Tk()
root.geometry("400x300")
root.title("Login Page")
tk.Label(root,text="Choose Your Gender : ").pack()
tk.Radiobutton(
    root,text="Male",value="Male"
    ).pack()
tk.Radiobutton(
    root,text="Femlae",value="Female"
    ).pack()
root.mainloop()
'''

#text
'''
Helps to display the text on window
'''
#bg
'''
Helps to define the background color to the text
'''
#Example - 7 [ Widget + Property ] [ text and bg ]
'''
import tkinter as tk
root = tk.Tk()
root.geometry("400x300")
root.title("Login Page")
tk.Label(root,
         text = "Welcome to Login Page",
         bg="lightgreen").pack()
root.mainloop()
'''

#fg - foreground
'''
Helps to define the text color
'''
#Example - 8 [ Widget + Property ] [ text and fg ]
'''
import tkinter as tk
root = tk.Tk()
root.geometry("400x300")
root.title("Login Page")
tk.Label(root,
         text = "Welcome to Login Page",
         bg="lightgreen",
         fg="red").pack()
root.mainloop()
'''

#width
'''
Helps to define width of the widget
'''
#Example - 9 [ Widget + Property ] [ text and width ]
'''
import tkinter as tk
root = tk.Tk()
root.geometry("400x300")
root.title("Login Page")
tk.Label(root,
         text = "Welcome to Login Page",
         bg="lightgreen",
         fg="red",
         width=30).pack()
root.mainloop()
'''

#font
'''
Helps to provide font style, font size and font decoration
'''
#Example - 10 [ Widget + Property ] [ text and font ]
'''
import tkinter as tk
root = tk.Tk()
root.geometry("500x300")
root.title("Login Page")
tk.Label(root,
         text = "Welcome to Login Page",
         bg="lightgreen",
         fg="red",
         width=27,
         font = ("Helvetica",20,"bold")).pack()
root.mainloop()
'''
#command
'''
Helps to Trigger the Functions
'''
#Example - 11 [ Widget + Property ] [ Button + command ]
import tkinter as tk
def hello():
    print("Button clicked")
root = tk.Tk()
root.geometry("500x300")
root.title("Login Page")
tk.Button(root,
         text = "Click ME!",
         bg="lightgreen",fg="red",width=20,command=hello,
         font = ("Helvetica",20,"bold")).pack()
root.mainloop()
