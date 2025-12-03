import tkinter as tk
from tkinter import messagebox

window = tk.Tk()
window.geometry("400x400")
window.title("Inetrest Calculator App")

def onclick():
    namee = (name.get())
    principall = float(principal.get())
    ratee = float(rate.get())
    yearss = float(years.get())
    simple_interest = principall * ratee/100 * yearss
    simple_interestt = round(simple_interest, 2)
    compound_interest = principall*(1 + ratee/100)**yearss - principall
    compound_interestt = round(compound_interest, 2)
    response1 = tk.Label(window, text = f"Hi {namee}, the simple interest for your bank account equates to {simple_interestt}.")
    response1.pack(padx = 10, pady = 10)
    response2 = tk.Label(window, text = f"Hi {namee}, the compound interest for your bank account equates to {compound_interestt}.")
    response2.pack(padx = 10, pady = 10)

label = tk.Label(window, text = "Enter your name below: ")
label.pack(padx = 10, pady = 10)
name = tk.Entry(window)
name.pack(padx = 10, pady = 10)
l1 = tk.Label(window, text = "Enter your principal amount of money you put in the bank account: ")
l1.pack(padx = 10, pady = 10)
principal = tk.Entry(window)
principal.pack(padx = 10, pady = 10)
l2 = tk.Label(window, text = "Enter the time in years of the duration of your bank account: ")
l2.pack(padx = 10, pady = 10)
years = tk.Entry(window)
years.pack(padx = 10, pady = 10)
l3 = tk.Label(window, text = "Enter the rate of interest % per year of your bank account: ")
l3.pack(padx = 10, pady = 10)
rate = tk.Entry(window)
rate.pack(padx = 10, pady = 10)
button = tk.Button(window, text = "Enter", bg = "#1DBC60", command = onclick)
button.pack(padx = 10, pady = 10)

window.mainloop()