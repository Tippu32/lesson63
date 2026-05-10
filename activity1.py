#Write a Python program to - create a Tkinter window, set title to it, and set its geometry. Then add these widgets to the window - Label, Button, Entry, Frame, and a Text box.
import tkinter as tk
# Create the main window
window = tk.Tk()
# Set the title of the window
window.title("My Tkinter Window")
# Set the geometry of the window
window.geometry("400x300")
# Create a Label widget
label = tk.Label(window, text="This is a Label")
label.pack()
# Create a Button widget
button = tk.Button(window, text="Click Me")
button.pack()
# Create an Entry widget
entry = tk.Entry(window)
entry.pack()
# Create a Frame widget
frame = tk.Frame(window, bg="lightblue", width=200, height=100)
frame.pack()
# Create a Text widget
text = tk.Text(window, height=5, width=30)
text.pack()
# Start the main event loop
window.mainloop()
