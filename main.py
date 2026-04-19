import json
import os

import customtkinter as ctk


APP_NAME = "VovchikTodo"

ctk.set_default_color_theme("blue")


class TodoApp(ctk.CTk):
    def __init__(self):
        super().__init__()

        self.title("To-Do List")
        self.geometry("460x780")
        self.minsize(400, 650)

        self.data_file = self.get_data_file()
        self.current_theme = "Light"
        self.tasks = []

        self.load_data()
        self.apply_saved_theme()

        self.grid_columnconfigure(0, weight=1)
        self.grid_rowconfigure(2, weight=1)

        self.apply_theme()
        self.build_header()
        self.build_input()
        self.build_task_list()
        self.render_tasks()

    def get_data_file(self):
        if os.name == "nt":
            base_dir = os.environ.get("APPDATA") or os.path.expanduser("~")
        else:
            base_dir = os.environ.get("XDG_DATA_HOME") or os.path.join(
                os.path.expanduser("~"),
                ".local",
                "share",
            )

        data_dir = os.path.join(base_dir, APP_NAME)
        os.makedirs(data_dir, exist_ok=True)
        return os.path.join(data_dir, "tasks.json")

    def load_data(self):
        if os.path.exists(self.data_file):
            try:
                with open(self.data_file, "r", encoding="utf-8") as file:
                    data = json.load(file)

                if isinstance(data, dict):
                    self.current_theme = data.get("theme", "Light")

                    tasks = data.get("tasks", [])
                    if isinstance(tasks, list):
                        valid_tasks = []
                        for task in tasks:
                            if isinstance(task, dict):
                                text = str(task.get("text", "")).strip()
                                done = bool(task.get("done", False))
                                if text:
                                    valid_tasks.append({"text": text, "done": done})
                        self.tasks = valid_tasks
                    else:
                        self.tasks = []

                    return
            except Exception:
                pass

        self.current_theme = "Light"
        self.tasks = []

    def save_data(self):
        data = {
            "theme": self.current_theme,
            "tasks": self.tasks,
        }

        os.makedirs(os.path.dirname(self.data_file), exist_ok=True)
        with open(self.data_file, "w", encoding="utf-8") as file:
            json.dump(data, file, ensure_ascii=False, indent=4)

    def apply_saved_theme(self):
        if self.current_theme == "Light":
            ctk.set_appearance_mode("light")
        elif self.current_theme == "Dark":
            ctk.set_appearance_mode("dark")
        else:
            ctk.set_appearance_mode("system")

    def get_colors(self):
        mode = ctk.get_appearance_mode().lower()

        if mode == "light":
            return {
                "bg": "#F2F2F7",
                "card": "#FFFFFF",
                "card_border": "#E5E5EA",
                "secondary": "#8E8E93",
                "text": "#000000",
                "blue": "#007AFF",
                "blue_hover": "#0062CC",
                "green": "#34C759",
                "green_hover": "#2DA94E",
                "delete_bg": "#FFF1F0",
                "delete_hover": "#FFE2DF",
                "delete_text": "#FF3B30",
                "input_bg": "#EAEAEE",
                "seg_bg": "#E9E9EE",
                "seg_selected": "#DCDCE1",
                "list_bg": "#F2F2F7",
                "scrollbar_button": "#C7C7CC",
                "scrollbar_hover": "#AEAEB2",
                "check_border": "#8E8E93",
            }
        else:
            return {
                "bg": "#000000",
                "card": "#1C1C1E",
                "card_border": "#2C2C2E",
                "secondary": "#8E8E93",
                "text": "#FFFFFF",
                "blue": "#0A84FF",
                "blue_hover": "#006EDC",
                "green": "#30D158",
                "green_hover": "#28B84D",
                "delete_bg": "#2C1A1A",
                "delete_hover": "#3A2020",
                "delete_text": "#FF453A",
                "input_bg": "#2C2C2E",
                "seg_bg": "#1C1C1E",
                "seg_selected": "#2C2C2E",
                "list_bg": "#000000",
                "scrollbar_button": "#3A3A3C",
                "scrollbar_hover": "#545458",
                "check_border": "#636366",
            }

    def apply_theme(self):
        self.colors = self.get_colors()
        self.configure(fg_color=self.colors["bg"])

    def build_header(self):
        self.header_frame = ctk.CTkFrame(self, fg_color="transparent")
        self.header_frame.grid(row=0, column=0, padx=20, pady=(18, 10), sticky="ew")
        self.header_frame.grid_columnconfigure(0, weight=1)

        self.title_label = ctk.CTkLabel(
            self.header_frame,
            text="My Tasks",
            font=ctk.CTkFont(size=32, weight="bold"),
            text_color=self.colors["text"],
        )
        self.title_label.grid(row=0, column=0, sticky="w")

        self.counter_label = ctk.CTkLabel(
            self.header_frame,
            text="0 задач",
            font=ctk.CTkFont(size=14),
            text_color=self.colors["secondary"],
        )
        self.counter_label.grid(row=1, column=0, pady=(4, 0), sticky="w")

        self.theme_menu = ctk.CTkSegmentedButton(
            self.header_frame,
            values=["Light", "Dark", "System"],
            command=self.change_theme,
            height=34,
            corner_radius=12,
            fg_color=self.colors["seg_bg"],
            selected_color=self.colors["blue"],
            selected_hover_color=self.colors["blue_hover"],
            unselected_color=self.colors["seg_bg"],
            unselected_hover_color=self.colors["seg_selected"],
            text_color=self.colors["text"],
        )
        self.theme_menu.grid(row=0, column=1, rowspan=2, padx=(10, 0), sticky="e")
        self.theme_menu.set(self.current_theme)

    def build_input(self):
        self.input_card = ctk.CTkFrame(
            self,
            fg_color=self.colors["card"],
            corner_radius=24,
            border_width=1,
            border_color=self.colors["card_border"],
        )
        self.input_card.grid(row=1, column=0, padx=16, pady=(0, 12), sticky="ew")
        self.input_card.grid_columnconfigure(0, weight=1)

        self.task_entry = ctk.CTkEntry(
            self.input_card,
            placeholder_text="Новая задача",
            height=52,
            corner_radius=18,
            border_width=0,
            fg_color=self.colors["input_bg"],
            text_color=self.colors["text"],
            placeholder_text_color=self.colors["secondary"],
            font=ctk.CTkFont(size=16),
        )
        self.task_entry.grid(row=0, column=0, padx=(14, 10), pady=14, sticky="ew")
        self.task_entry.bind("<Return>", lambda event: self.add_task())

        self.add_button = ctk.CTkButton(
            self.input_card,
            text="+",
            width=52,
            height=52,
            corner_radius=18,
            fg_color=self.colors["blue"],
            hover_color=self.colors["blue_hover"],
            text_color="#FFFFFF",
            font=ctk.CTkFont(size=26, weight="bold"),
            command=self.add_task,
        )
        self.add_button.grid(row=0, column=1, padx=(0, 14), pady=14)

    def build_task_list(self):
        self.list_frame = ctk.CTkScrollableFrame(
            self,
            fg_color=self.colors["list_bg"],
            corner_radius=0,
            scrollbar_button_color=self.colors["scrollbar_button"],
            scrollbar_button_hover_color=self.colors["scrollbar_hover"],
        )
        self.list_frame.grid(row=2, column=0, padx=10, pady=(0, 14), sticky="nsew")
        self.list_frame.grid_columnconfigure(0, weight=1)

    def rebuild_task_list(self):
        self.list_frame.destroy()
        self.build_task_list()

    def refresh_ui_colors(self):
        self.apply_theme()

        self.title_label.configure(text_color=self.colors["text"])
        self.counter_label.configure(text_color=self.colors["secondary"])

        self.theme_menu.configure(
            fg_color=self.colors["seg_bg"],
            selected_color=self.colors["blue"],
            selected_hover_color=self.colors["blue_hover"],
            unselected_color=self.colors["seg_bg"],
            unselected_hover_color=self.colors["seg_selected"],
            text_color=self.colors["text"],
        )

        self.input_card.configure(
            fg_color=self.colors["card"],
            border_color=self.colors["card_border"],
        )

        self.task_entry.configure(
            fg_color=self.colors["input_bg"],
            text_color=self.colors["text"],
            placeholder_text_color=self.colors["secondary"],
        )

        self.add_button.configure(
            fg_color=self.colors["blue"],
            hover_color=self.colors["blue_hover"],
        )

        self.rebuild_task_list()
        self.render_tasks()

    def change_theme(self, value):
        self.current_theme = value

        if value == "Light":
            ctk.set_appearance_mode("light")
        elif value == "Dark":
            ctk.set_appearance_mode("dark")
        else:
            ctk.set_appearance_mode("system")

        self.save_data()
        self.refresh_ui_colors()

    def render_tasks(self):
        for widget in self.list_frame.winfo_children():
            widget.destroy()

        total = len(self.tasks)
        done = sum(1 for task in self.tasks if task["done"])
        self.counter_label.configure(text=f"{total} задач · выполнено {done}")

        if not self.tasks:
            empty_card = ctk.CTkFrame(
                self.list_frame,
                fg_color=self.colors["card"],
                corner_radius=28,
                border_width=1,
                border_color=self.colors["card_border"],
                height=180,
            )
            empty_card.grid(row=0, column=0, padx=6, pady=20, sticky="ew")
            empty_card.grid_columnconfigure(0, weight=1)

            empty_title = ctk.CTkLabel(
                empty_card,
                text="Задач пока нет",
                font=ctk.CTkFont(size=22, weight="bold"),
                text_color=self.colors["text"],
            )
            empty_title.grid(row=0, column=0, pady=(42, 8))

            empty_subtitle = ctk.CTkLabel(
                empty_card,
                text="Добавь первую задачу сверху",
                font=ctk.CTkFont(size=15),
                text_color=self.colors["secondary"],
            )
            empty_subtitle.grid(row=1, column=0, pady=(0, 42))
            return

        for index, task in enumerate(self.tasks):
            card = ctk.CTkFrame(
                self.list_frame,
                fg_color=self.colors["card"],
                corner_radius=24,
                border_width=1,
                border_color=self.colors["card_border"],
            )
            card.grid(row=index, column=0, padx=6, pady=7, sticky="ew")
            card.grid_columnconfigure(1, weight=1)

            done_var = ctk.BooleanVar(value=task["done"])

            check = ctk.CTkCheckBox(
                card,
                text="",
                width=24,
                checkbox_width=24,
                checkbox_height=24,
                corner_radius=12,
                border_width=2,
                fg_color=self.colors["green"],
                hover_color=self.colors["green_hover"],
                border_color=self.colors["check_border"],
                variable=done_var,
                command=lambda i=index, var=done_var: self.toggle_task(i, var),
            )
            check.grid(row=0, column=0, padx=(16, 12), pady=16)

            text_label = ctk.CTkLabel(
                card,
                text=task["text"],
                anchor="w",
                justify="left",
                wraplength=220,
                font=ctk.CTkFont(size=16, overstrike=task["done"]),
                text_color=self.colors["secondary"] if task["done"] else self.colors["text"],
            )
            text_label.grid(row=0, column=1, padx=(0, 8), pady=18, sticky="ew")

            delete_button = ctk.CTkButton(
                card,
                text="Удалить",
                width=90,
                height=34,
                corner_radius=16,
                fg_color=self.colors["delete_bg"],
                hover_color=self.colors["delete_hover"],
                text_color=self.colors["delete_text"],
                font=ctk.CTkFont(size=13, weight="bold"),
                command=lambda i=index: self.delete_task(i),
            )
            delete_button.grid(row=0, column=2, padx=(6, 14), pady=16)

    def add_task(self):
        text = self.task_entry.get().strip()
        if text:
            self.tasks.insert(0, {"text": text, "done": False})
            self.task_entry.delete(0, "end")
            self.save_data()
            self.render_tasks()

    def toggle_task(self, index, var):
        self.tasks[index]["done"] = var.get()
        self.save_data()
        self.render_tasks()

    def delete_task(self, index):
        del self.tasks[index]
        self.save_data()
        self.render_tasks()


if __name__ == "__main__":
    app = TodoApp()
    app.mainloop()
