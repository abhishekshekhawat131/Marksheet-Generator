from tkinter import *
from tkinter.messagebox import askokcancel
win = Tk() #Start 

# Initialize StringVar and DoubleVar BEFORE using them
S1 = StringVar()  # For student name
S2 = DoubleVar()  # For Python
S3 = DoubleVar()  # For SQL
S4 = DoubleVar()  # For Probability
S5 = DoubleVar()  # For Power BI
S6 = DoubleVar()  # For ML

def get_data():
    name = S1.get()
    Python = S2.get()
    SQL = S3.get()
    Probability = S4.get()
    Power = S5.get()
    ML = S6.get()

    Total = Python + SQL + Probability + Power + ML
    Percentage = (Total/500)*100
    div = ""

    if Percentage >= 60:
        div = "1st Div"
    elif Percentage < 60 and Percentage >= 50:
        div = "2nd Div"
    elif Percentage < 50 and Percentage >= 35:
        div = "3rd Div"
    else:
        div = "Fail"

    messagebox(name, Total, Percentage, div)

def messagebox(*data):
    print_1 = f"""
Name: {data[0]}
Total: {data[1]}
Percentage: {data[2]:.2f}%
Division: {data[3]}
    """
    askokcancel(title="School Marksheet Generator", message=print_1)

win.title("School Marksheet Generator")
win.config(bg = "pink")
win.iconbitmap(r"C:\Users\Dell\Downloads\calculatorr.ico")
win.geometry("700x800")
win.resizable(False,False)

#------------------------------------------------------------
#title Name
school_name = Label(win, text="School Marksheet Generator",
                    font=("Times New Roman", 20, "bold"),
                    bg="Pink")
school_name.place(x=100, y=20, height=40, width=500)

#---------------------------------------------------------------
# Name Entry
st_name = Label(win, text="Student Name",
                font=("Times New Roman", 20, "bold"),
                bg="grey")
st_name.place(x=50, y=80, height=40, width=200)

st_name_entry = Entry(win,
                font=("Times New Roman", 20, "bold"),
                bg="Pink", textvariable=S1)
st_name_entry.place(x=270, y=80, height=40, width=250)

#---------------------------------------------------------------
#Subject Name2
subject_name = Label(win, text="Subject Number",
                    font=("Times New Roman", 15, "bold"),
                    bg="grey")
subject_name.place(x=70, y=140, height=40, width=560)

#-----------------------------------------------------------------
# Python
Python_name = Label(win, text="Python",
                font=("Times New Roman", 20, "bold"),
                bg="grey")
Python_name.place(x=50, y=200, height=40, width=200)
Python_name_entry = Entry(win,
                font=("Times New Roman", 20, "bold"),
                bg="Pink",
                textvariable=S2)
Python_name_entry.place(x=270, y=200, height=40, width=250)

#--------------------------------------------------------------------
# SQL
SQL_name = Label(win, text="SQL",
                font=("Times New Roman", 20, "bold"),
                bg="grey")
SQL_name.place(x=50, y=260, height=40, width=200)
SQL_name_entry = Entry(win,
                font=("Times New Roman", 20, "bold"),
                bg="Pink",
                textvariable=S3)
SQL_name_entry.place(x=270, y=260, height=40, width=250)

#--------------------------------------------------------------------
# Probability
Probability_name = Label(win, text="Probability",
                font=("Times New Roman", 20, "bold"),
                bg="grey")
Probability_name.place(x=50, y=320, height=40, width=200)
Probability_name_entry = Entry(win,
                font=("Times New Roman", 20, "bold"),
                bg="Pink",
                textvariable=S4)
Probability_name_entry.place(x=270, y=320, height=40, width=250)

#--------------------------------------------------------------------
# Power BI
Power_name = Label(win, text="Power BI",
                font=("Times New Roman", 20, "bold"),
                bg="grey")
Power_name.place(x=50, y=380, height=40, width=200)
Power_name_entry = Entry(win,
                font=("Times New Roman", 20, "bold"),
                bg="Pink",
                textvariable=S5)
Power_name_entry.place(x=270, y=380, height=40, width=250)

#---------------------------------------------------------------
# ML
ML_name = Label(win, text="ML",
                font=("Times New Roman", 20, "bold"),
                bg="grey")
ML_name.place(x=50, y=440, height=40, width=200)
ML_name_entry = Entry(win,
                font=("Times New Roman", 20, "bold"),
                bg="Pink",
                textvariable=S6)
ML_name_entry.place(x=270, y=440, height=40, width=250)

#------------------------------------------------------------------
# Button
button = Button(win, text="Done",
                font=("Times New Roman", 20, "bold"),
                bg="Pink", command=get_data)
button.place(x=250, y=500, height=40, width=200)

win.mainloop()