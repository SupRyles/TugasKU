import customtkinter as ctk
from tkinter import messagebox
import todolist

ctk.set_appearance_mode("light")
ctk.set_default_color_theme("blue")

APP_NAME = "TugasKU"

# Memuat data dari JSON
tasks, storage_active = todolist.muat_tugas()

current_filter = "All"

COLORS = {
    "light": {
        "background": "#F7F8FA",
        "sidebar": "#FFFFFF",
        "card": "#FFFFFF",
        "text": "#202124",
        "secondary": "#777777",
        "border": "#E5E7EB",
        "accent": "#4263EB",
        "danger": "#E05252",
        "input": "#F1F3F5",
    },

    "dark": {
        "background": "#18191D",
        "sidebar": "#202127",
        "card": "#262830",
        "text": "#F1F1F1",
        "secondary": "#A0A2AA",
        "border": "#383A43",
        "accent": "#6C83F5",
        "danger": "#E36A6A",
        "input": "#30323A",
    }
}

dark_mode = False


def get_colors():
    return COLORS["dark"] if dark_mode else COLORS["light"]

app = ctk.CTk()

app.title(APP_NAME)
app.geometry("850x650")
app.minsize(650, 550)

app.grid_columnconfigure(1, weight=1)
app.grid_rowconfigure(0, weight=1)

sidebar = ctk.CTkFrame(
    app,
    width=210,
    corner_radius=0,
    border_width=0
)

sidebar.grid(row=0, column=0, sticky="nsew")
sidebar.grid_propagate(False)

logo = ctk.CTkLabel(
    sidebar,
    text="✓  TugasKU",
    font=("Segoe UI", 25, "bold")
)

logo.pack(anchor="w", padx=25, pady=(35, 8))

logo_subtitle = ctk.CTkLabel(
    sidebar,
    text="Your personal task manager",
    font=("Segoe UI", 11)
)

logo_subtitle.pack(anchor="w", padx=27, pady=(0, 40))

nav_title = ctk.CTkLabel(
    sidebar,
    text="WORKSPACE",
    font=("Segoe UI", 10, "bold")
)

nav_title.pack(anchor="w", padx=25, pady=(0, 12))

nav_button = ctk.CTkButton(
    sidebar,
    text="☷   My Tasks",
    anchor="w",
    height=42,
    corner_radius=8,
    command=lambda: change_filter("All")
)

nav_button.pack(fill="x", padx=15, pady=4)

sidebar_stats = ctk.CTkFrame(
    sidebar,
    fg_color="transparent"
)

sidebar_stats.pack(side="bottom", fill="x", padx=20, pady=25)

sidebar_stats_label = ctk.CTkLabel(
    sidebar_stats,
    text="TASK PROGRESS",
    font=("Segoe UI", 10, "bold")
)

sidebar_stats_label.pack(anchor="w", pady=(0, 10))

progress_bar = ctk.CTkProgressBar(
    sidebar_stats,
    height=8,
    corner_radius=10
)

progress_bar.pack(fill="x", pady=5)

progress_text = ctk.CTkLabel(
    sidebar_stats,
    text="0% completed",
    font=("Segoe UI", 11)
)

progress_text.pack(anchor="w", pady=5)

main_frame = ctk.CTkFrame(
    app,
    corner_radius=0
)

main_frame.grid(
    row=0,
    column=1,
    sticky="nsew",
    padx=0,
    pady=0
)

main_frame.grid_columnconfigure(0, weight=1)
main_frame.grid_rowconfigure(3, weight=1)

header = ctk.CTkFrame(
    main_frame,
    fg_color="transparent"
)

header.grid(
    row=0,
    column=0,
    sticky="ew",
    padx=35,
    pady=(30, 10)
)

header.grid_columnconfigure(0, weight=1)

header_title = ctk.CTkLabel(
    header,
    text="My Tasks",
    font=("Segoe UI", 27, "bold")
)

header_title.grid(row=0, column=0, sticky="w")

header_subtitle = ctk.CTkLabel(
    header,
    text="Manage your daily activities",
    font=("Segoe UI", 12)
)

header_subtitle.grid(row=1, column=0, sticky="w", pady=(4, 0))


# THEME SWITCH
theme_switch = ctk.CTkSwitch(
    header,
    text="Dark Mode",
    font=("Segoe UI", 11),
    command=lambda: toggle_theme()
)

theme_switch.grid(row=0, column=1, rowspan=2, padx=(10, 0))

input_frame = ctk.CTkFrame(
    main_frame,
    corner_radius=12,
    border_width=1
)

input_frame.grid(
    row=1,
    column=0,
    sticky="ew",
    padx=35,
    pady=15
)

input_frame.grid_columnconfigure(0, weight=1)

task_entry = ctk.CTkEntry(
    input_frame,
    placeholder_text="What needs to be done?",
    height=45,
    font=("Segoe UI", 13),
    border_width=0
)

task_entry.grid(
    row=0,
    column=0,
    sticky="ew",
    padx=(15, 8),
    pady=12
)

add_button = ctk.CTkButton(
    input_frame,
    text="+ Add Task",
    width=110,
    height=40,
    corner_radius=8,
    command=lambda: add_task()
)

add_button.grid(
    row=0,
    column=1,
    padx=(5, 12),
    pady=12
)

filter_frame = ctk.CTkFrame(
    main_frame,
    fg_color="transparent"
)

filter_frame.grid(
    row=2,
    column=0,
    sticky="ew",
    padx=35,
    pady=(10, 5)
)

filter_frame.grid_columnconfigure(0, weight=1)

task_count = ctk.CTkLabel(
    filter_frame,
    text="0 tasks",
    font=("Segoe UI", 12)
)

task_count.grid(row=0, column=0, sticky="w")

filter_buttons = ctk.CTkSegmentedButton(
    filter_frame,
    values=["All", "Active", "Completed"],
    command=lambda value: change_filter(value),
    height=32
)

filter_buttons.grid(row=0, column=1, sticky="e")
filter_buttons.set("All")

task_container = ctk.CTkScrollableFrame(
    main_frame,
    corner_radius=10,
    fg_color="transparent"
)

task_container.grid(
    row=3,
    column=0,
    sticky="nsew",
    padx=35,
    pady=(10, 25)
)

def save_data():
    success = todolist.simpan_tugas(
        tasks,
        storage_active
    )

    if success:
        status_label.configure(
            text="Changes saved",
            text_color=get_colors()["secondary"]
        )
    else:
        status_label.configure(
            text="Changes are not saved permanently",
            text_color=get_colors()["danger"]
        )

    return success

def add_task(event=None):
    title = task_entry.get().strip()

    if not title:
        messagebox.showwarning(
            "Empty Task",
            "Please enter a task name."
        )
        return

    tasks.append({
        "judul": title,
        "selesai": False
    })

    save_data()

    task_entry.delete(0, "end")

    change_filter("All")
    refresh_tasks()

task_entry.bind("<Return>", add_task)

def toggle_task(task, variable):
    task["selesai"] = variable.get() == "on"

    save_data()
    refresh_tasks()

def delete_task(task):
    confirm = messagebox.askyesno(
        "Delete Task",
        f"Delete '{task['judul']}'?"
    )

    if not confirm:
        return

    tasks.remove(task)

    save_data()
    refresh_tasks()

def change_filter(value):
    global current_filter

    current_filter = value

    filter_buttons.set(value)

    refresh_tasks()

def update_statistics():
    total = len(tasks)

    completed = sum(
        1 for task in tasks
        if task["selesai"]
    )

    remaining = total - completed

    task_count.configure(
        text=f"{total} tasks  •  {remaining} remaining"
    )

    percentage = (
        completed / total
        if total > 0 else 0
    )

    progress_bar.set(percentage)

    progress_text.configure(
        text=f"{int(percentage * 100)}% completed"
    )

def refresh_tasks():
    for widget in task_container.winfo_children():
        widget.destroy()

    update_statistics()

    filtered_tasks = []

    for task in tasks:

        if current_filter == "Active" and task["selesai"]:
            continue

        if current_filter == "Completed" and not task["selesai"]:
            continue

        filtered_tasks.append(task)

    if not filtered_tasks:
        empty_text = {
            "All": "No tasks yet.\nAdd your first task above!",
            "Active": "No active tasks.\nYou're all caught up!",
            "Completed": "No completed tasks yet."
        }

        empty_label = ctk.CTkLabel(
            task_container,
            text=empty_text[current_filter],
            font=("Segoe UI", 14),
            justify="center"
        )

        empty_label.pack(
            pady=65
        )

        return

    for task in filtered_tasks:

        task_card = ctk.CTkFrame(
            task_container,
            height=65,
            corner_radius=10,
            border_width=1
        )

        task_card.pack(
            fill="x",
            pady=5
        )

        task_card.pack_propagate(False)

        task_card.grid_columnconfigure(0, weight=1)

        variable = ctk.StringVar(
            value="on" if task["selesai"] else "off"
        )

        checkbox = ctk.CTkCheckBox(
            task_card,
            text=task["judul"],
            variable=variable,
            onvalue="on",
            offvalue="off",
            command=lambda t=task, v=variable: toggle_task(t, v),
            font=("Segoe UI", 13),
            checkbox_width=20,
            checkbox_height=20,
            corner_radius=6
        )

        checkbox.grid(
            row=0,
            column=0,
            sticky="w",
            padx=18,
            pady=20
        )

        delete_button = ctk.CTkButton(
            task_card,
            text="×",
            width=32,
            height=32,
            corner_radius=7,
            fg_color="transparent",
            text_color=get_colors()["danger"],
            hover_color=("#FCE8E8", "#493030"),
            font=("Segoe UI", 20, "bold"),
            command=lambda t=task: delete_task(t)
        )

        delete_button.grid(
            row=0,
            column=1,
            padx=12
        )

status_label = ctk.CTkLabel(
    main_frame,
    text="",
    font=("Segoe UI", 10)
)

status_label.grid(
    row=4,
    column=0,
    sticky="e",
    padx=35,
    pady=(0, 10)
)

def toggle_theme():
    global dark_mode

    dark_mode = bool(theme_switch.get())

    mode = "dark" if dark_mode else "light"

    ctk.set_appearance_mode(mode)

    apply_theme()


def apply_theme():
    color = get_colors()

    app.configure(
        fg_color=color["background"]
    )

    sidebar.configure(
        fg_color=color["sidebar"]
    )

    main_frame.configure(
        fg_color=color["background"]
    )

    input_frame.configure(
        fg_color=color["card"],
        border_color=color["border"]
    )

    task_container.configure(
        fg_color="transparent"
    )

    logo.configure(
        text_color=color["accent"]
    )

    logo_subtitle.configure(
        text_color=color["secondary"]
    )

    nav_title.configure(
        text_color=color["secondary"]
    )

    nav_button.configure(
        fg_color=color["accent"],
        hover_color=color["accent"],
        text_color="#FFFFFF"
    )

    header_title.configure(
        text_color=color["text"]
    )

    header_subtitle.configure(
        text_color=color["secondary"]
    )

    task_entry.configure(
        fg_color=color["input"],
        text_color=color["text"],
        placeholder_text_color=color["secondary"]
    )

    add_button.configure(
        fg_color=color["accent"],
        hover_color=color["accent"]
    )

    task_count.configure(
        text_color=color["secondary"]
    )

    filter_buttons.configure(
        fg_color=color["input"],
        selected_color=color["accent"],
        selected_hover_color=color["accent"],
        unselected_color=color["input"],
        unselected_hover_color=color["border"],
        text_color=color["text"]
    )

    sidebar_stats_label.configure(
        text_color=color["secondary"]
    )

    progress_bar.configure(
        progress_color=color["accent"],
        fg_color=color["border"]
    )

    progress_text.configure(
        text_color=color["secondary"]
    )

    status_label.configure(
        text_color=color["secondary"]
    )

    refresh_tasks()


apply_theme()

if not storage_active:
    status_label.configure(
        text="Warning: JSON storage unavailable",
        text_color=get_colors()["danger"]
    )

refresh_tasks()

app.mainloop()
