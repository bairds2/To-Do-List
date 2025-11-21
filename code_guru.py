"""
    Name: code_guru.py
    Author: Savannah Baird
    Created: 11/19/25
    Purpose: 
"""
# This is AI generated code that I commented to show my understanding
# import tkinter to make a gui
import tkinter as tk

# define the Todo class
class TodoApp:
    def __init__(self, root):
        self.root = root
        self.root.title("To-Do List")
        # Create an empty list
        self.tasks = []

        # Allows for user entry to add a task
        self.task_entry = tk.Entry(root, width=40)
        self.task_entry.pack(pady=10)

        # A Button to add the entered task to the list box
        self.add_button = tk.Button(root, text="Add Task", command=self.add_task) # self.add_task calls the add_task method
        self.add_button.pack()

        # Listbox gives a place for the added items to be listed
        self.listbox = tk.Listbox(root, width=50, height=10)
        self.listbox.pack(pady=10)

        # A buttond to delete a task when it is completed
        self.delete_button = tk.Button(root, text="Delete Task", command=self.delete_task) # self.delete_tak calls the delete task method
        self.delete_button.pack()
    
    # Creates the ability to add the task
    def add_task(self):
        # gets the task 
        task = self.task_entry.get()
        if task:
            self.tasks.append(task)             
            self.listbox.insert(tk.END, task)   # adds the task to the end of the listbox
            self.task_entry.delete(0, tk.END)

    # Creates the ability to delete a task
    def delete_task(self):
        # uses the selected task in the listbox to know which task to delete
        selected = self.listbox.curselection()
        if selected:
            index = selected[0]
            self.listbox.delete(index)  # Deletes the selected task
            self.tasks.pop(index)

root = tk.Tk()
app = TodoApp(root)
root.mainloop()