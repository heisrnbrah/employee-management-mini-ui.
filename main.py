
import tkinter as tk

# 1. Create the main window
root = tk.Tk()
root.title("Employee Management")
root.geometry("900x550")


# 2. Create the left-side navigation area
sidebar = tk.Frame(root, width=200, bg="lightgray")
sidebar.pack(side="left", fill="y")
sidebar.pack_propagate(False)


# 3. Create the right-side content area
content_frame = tk.Frame(root, bg="white")
content_frame.pack(side="right", fill="both", expand=True)


# 4. Create navigation buttons
employee_button = tk.Button(sidebar, text="Employee")
developer_button = tk.Button(sidebar, text="Developer")
manager_button = tk.Button(sidebar, text="Manager")

employee_button.pack(fill="x", padx=12, pady=12)
developer_button.pack(fill="x", padx=12, pady=12)
manager_button.pack(fill="x", padx=12, pady=12)


# 5. Function to clear previous content
def clear_content():
    for widget in content_frame.winfo_children():
        widget.destroy()


# 6. Employee section
def show_employee():
    clear_content()

    title = tk.Label(
        content_frame,
        text="Employee Section",
        font=("Arial", 22),
        bg="white"
    )
    title.pack(pady=50)


# 7. Developer section
def show_developer():
    clear_content()

    title = tk.Label(
        content_frame,
        text="Developer Section",
        font=("Arial", 22),
        bg="white"
    )
    title.pack(pady=50)


# 8. Manager section
def show_manager():
    clear_content()

    title = tk.Label(
        content_frame,
        text="Manager Section",
        font=("Arial", 22),
        bg="white"
    )
    title.pack(pady=50)


# 9. Connect buttons to their functions
employee_button.config(command=show_employee)
developer_button.config(command=show_developer)
manager_button.config(command=show_manager)


# 10. Start the application
root.mainloop()
