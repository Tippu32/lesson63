#Write a Python program to - create a Tkinter window, set title to it, and set its geometry. Then create a Tkinter grid of three rows and three columns, add Labels as widgets and also add padding.
import tkinter as tk
# Create the main window
window = tk.Tk()
# Set the title of the window
window.title("Tkinter Grid Example")
# Set the geometry of the window
window.geometry("400x300")
# Create Labels and add them to the grid with padding
label1 = tk.Label(window, text="Label 1", bg="lightgray")
label1.grid(row=0, column=0, padx=10, pady=10
)
label2 = tk.Label(window, text="Label 2", bg="lightgray")
label2.grid(row=0, column=1, padx=10, pady=10)
label3 = tk.Label(window, text="Label 3", bg="lightgray")
label3.grid(row=0, column=2, padx=10, pady=10)
label4 = tk.Label(window, text="Label 4", bg="lightgray")
label4.grid(row=1, column=0, padx=10, pady=10)
label5 = tk.Label(window, text="Label 5", bg="lightgray")
label5.grid(row=1, column=1, padx=10, pady=10)
label6 = tk.Label(window, text="Label 6", bg="lightgray")
label6.grid(row=1, column=2, padx=10, pady=10)
label7 = tk.Label(window, text="Label 7", bg="lightgray")
label7.grid(row=2, column=0, padx=10, pady=10)
label8 = tk.Label(window, text="Label 8", bg="lightgray")
label8.grid(row=2, column=1, padx=10, pady=10)
label9 = tk.Label(window, text="Label 9", bg="lightgray")
label9.grid(row=2, column=2, padx=10, pady=10)
# Start the main event loop
window.mainloop()