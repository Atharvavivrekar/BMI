from tkinter import *
from tkinter import messagebox 

root = Tk()
root.geometry("500x500")
root.config(background = "blue")

def calculate():
    h = float(height.get())
    w = float(weight.get())
    bmi = w/(h**2)
    message = ""
    if bmi < 18.5 :
        print("You are underweight!")
        message = "You are underweight"
    elif bmi < 24.9 :
        print("You are healthy")
        message = "You are healthy"
    elif bmi < 29.9 :
        print("You are overweight")
        message = "You are overweight"
    else :
        print("you are obese")
        message = "you are obese "
    messagebox.showinfo("Your BMI", message)



Label(root, text = "Lets check Your health").pack()
Label(root, text = "Enter height(m)").place(x = 50, y = 80)
Label(root, text = "Enter weight(kg)").place(x= 50, y = 150)
height = Entry(root)
height.place(x = 200, y = 80)
weight = Entry(root)
weight.place(x= 200, y = 150)

Button(root, text = "Calculate BMI", command = calculate).place(x = 100, y = 250)

root.mainloop()