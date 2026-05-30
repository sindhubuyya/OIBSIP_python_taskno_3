import tkinter as tk
from tkinter import messagebox
import string
import secrets
import random
import pyperclip


class ToolTip:
    def __init__(self, widget, text):
        self.widget = widget
        self.text = text
        self.tip_window = None
        widget.bind("<Enter>", self.show)
        widget.bind("<Leave>", self.hide)

    def show(self, event=None):
        if self.tip_window or not self.text:
            return
        x = self.widget.winfo_rootx() + 20
        y = self.widget.winfo_rooty() + self.widget.winfo_height() + 5
        self.tip_window = tw = tk.Toplevel(self.widget)
        tw.wm_overrideredirect(True)
        tw.wm_geometry(f"+{x}+{y}")
        label = tk.Label(
            tw,
            text=self.text,
            justify=tk.LEFT,
            background="#333333",
            foreground="#ffffff",
            relief=tk.SOLID,
            borderwidth=1,
            font=("Segoe UI", 9),
            padx=6,
            pady=3,
        )
        label.pack()

    def hide(self, event=None):
        if self.tip_window:
            self.tip_window.destroy()
            self.tip_window = None


class PasswordGeneratorApp(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Advanced Password Generator")
        self.configure(bg="#2b2b2b")
        self.resizable(False, False)
        self.copy_after_id = None
        self._build_variables()
        self._build_widgets()
        self._center_window()

    def _build_variables(self):
        self.length = tk.IntVar(value=16)
        self.length_text = tk.StringVar(value=str(self.length.get()))
        self.use_upper = tk.BooleanVar(value=True)
        self.use_lower = tk.BooleanVar(value=True)
        self.use_digits = tk.BooleanVar(value=True)
        self.use_symbols = tk.BooleanVar(value=True)
        self.enforce_upper = tk.BooleanVar(value=False)
        self.enforce_lower = tk.BooleanVar(value=False)
        self.enforce_digits = tk.BooleanVar(value=False)
        self.enforce_symbols = tk.BooleanVar(value=False)
        self.exclusion_text = tk.StringVar()
        self.password_text = tk.StringVar()
        self.length_text.trace_add("write", self._on_length_text_change)

    def _build_widgets(self):
        pad = 12
        frame = tk.Frame(self, bg="#2b2b2b")
        frame.pack(padx=pad, pady=pad)

        tk.Label(frame, text="Password Length", bg="#2b2b2b", fg="#ffffff", font=("Segoe UI", 10, "bold")).grid(row=0, column=0, sticky="w")
        length_frame = tk.Frame(frame, bg="#2b2b2b")
        length_frame.grid(row=1, column=0, sticky="ew", pady=(4, 12))
        self.length_scale = tk.Scale(
            length_frame,
            from_=6,
            to=64,
            orient="horizontal",
            variable=self.length,
            command=self._on_length_scale_change,
            bg="#2b2b2b",
            fg="#ffffff",
            troughcolor="#444444",
            highlightthickness=0,
            length=320,
            activebackground="#4CAF50",
        )
        self.length_scale.pack(side="left", fill="x", expand=True)
        self.length_entry = tk.Entry(
            length_frame,
            textvariable=self.length_text,
            width=4,
            justify="center",
            bg="#1e1e1e",
            fg="#ffffff",
            insertbackground="#ffffff",
            relief="flat",
            validate="key",
            validatecommand=(self.register(self._validate_length_entry), "%P"),
        )
        self.length_entry.pack(side="left", padx=(10, 0))

        options_label = tk.Label(frame, text="Character Set Options", bg="#2b2b2b", fg="#ffffff", font=("Segoe UI", 10, "bold"))
        options_label.grid(row=2, column=0, sticky="w")
        options_frame = tk.Frame(frame, bg="#2b2b2b")
        options_frame.grid(row=3, column=0, sticky="w", pady=(4, 12))
        tk.Checkbutton(options_frame, text="Uppercase Letters", variable=self.use_upper, bg="#2b2b2b", fg="#ffffff", selectcolor="#2b2b2b", activebackground="#2b2b2b", activeforeground="#ffffff", highlightthickness=0).grid(row=0, column=0, sticky="w")
        tk.Checkbutton(options_frame, text="Lowercase Letters", variable=self.use_lower, bg="#2b2b2b", fg="#ffffff", selectcolor="#2b2b2b", activebackground="#2b2b2b", activeforeground="#ffffff", highlightthickness=0).grid(row=1, column=0, sticky="w")
        tk.Checkbutton(options_frame, text="Numbers", variable=self.use_digits, bg="#2b2b2b", fg="#ffffff", selectcolor="#2b2b2b", activebackground="#2b2b2b", activeforeground="#ffffff", highlightthickness=0).grid(row=0, column=1, sticky="w", padx=20)
        tk.Checkbutton(options_frame, text="Symbols", variable=self.use_symbols, bg="#2b2b2b", fg="#ffffff", selectcolor="#2b2b2b", activebackground="#2b2b2b", activeforeground="#ffffff", highlightthickness=0).grid(row=1, column=1, sticky="w", padx=20)

        rules_label = tk.Label(frame, text="Security Rules", bg="#2b2b2b", fg="#ffffff", font=("Segoe UI", 10, "bold"))
        rules_label.grid(row=4, column=0, sticky="w")
        rules_frame = tk.Frame(frame, bg="#2b2b2b")
        rules_frame.grid(row=5, column=0, sticky="w", pady=(4, 12))
        tk.Checkbutton(rules_frame, text="Ensure at least 1 uppercase", variable=self.enforce_upper, bg="#2b2b2b", fg="#ffffff", selectcolor="#2b2b2b", activebackground="#2b2b2b", activeforeground="#ffffff", highlightthickness=0).grid(row=0, column=0, sticky="w")
        tk.Checkbutton(rules_frame, text="Ensure at least 1 lowercase", variable=self.enforce_lower, bg="#2b2b2b", fg="#ffffff", selectcolor="#2b2b2b", activebackground="#2b2b2b", activeforeground="#ffffff", highlightthickness=0).grid(row=1, column=0, sticky="w")
        tk.Checkbutton(rules_frame, text="Ensure at least 1 number", variable=self.enforce_digits, bg="#2b2b2b", fg="#ffffff", selectcolor="#2b2b2b", activebackground="#2b2b2b", activeforeground="#ffffff", highlightthickness=0).grid(row=0, column=1, sticky="w", padx=20)
        tk.Checkbutton(rules_frame, text="Ensure at least 1 symbol", variable=self.enforce_symbols, bg="#2b2b2b", fg="#ffffff", selectcolor="#2b2b2b", activebackground="#2b2b2b", activeforeground="#ffffff", highlightthickness=0).grid(row=1, column=1, sticky="w", padx=20)

        exclusion_label = tk.Label(frame, text="Exclude Characters", bg="#2b2b2b", fg="#ffffff", font=("Segoe UI", 10, "bold"))
        exclusion_label.grid(row=6, column=0, sticky="w")
        self.exclusion_entry = tk.Entry(
            frame,
            textvariable=self.exclusion_text,
            bg="#1e1e1e",
            fg="#ffffff",
            insertbackground="#ffffff",
            relief="flat",
            width=42,
        )
        self.exclusion_entry.grid(row=7, column=0, sticky="w", pady=(4, 12))
        ToolTip(self.exclusion_entry, "Type characters to remove from the pool, e.g. O0Il1 to avoid confusing symbols.")

        password_label = tk.Label(frame, text="Generated Password", bg="#2b2b2b", fg="#ffffff", font=("Segoe UI", 10, "bold"))
        password_label.grid(row=8, column=0, sticky="w")
        self.password_entry = tk.Entry(
            frame,
            textvariable=self.password_text,
            bg="#1e1e1e",
            fg="#ffffff",
            insertbackground="#ffffff",
            readonlybackground="#1e1e1e",
            disabledforeground="#ffffff",
            relief="flat",
            width=42,
            state="readonly",
        )
        self.password_entry.grid(row=9, column=0, sticky="w", pady=(4, 4))

        self.strength_label = tk.Label(frame, text="Strength: ", bg="#2b2b2b", fg="#ffffff", font=("Segoe UI", 10, "bold"))
        self.strength_label.grid(row=10, column=0, sticky="w", pady=(0, 12))

        buttons_frame = tk.Frame(frame, bg="#2b2b2b")
        buttons_frame.grid(row=11, column=0, sticky="ew")
        generate_button = tk.Button(
            buttons_frame,
            text="Generate Password",
            command=self._on_generate,
            bg="#4CAF50",
            fg="#ffffff",
            activebackground="#6fbf73",
            relief="flat",
            padx=12,
            pady=8,
        )
        generate_button.grid(row=0, column=0, padx=(0, 6))
        copy_button = tk.Button(
            buttons_frame,
            text="Copy to Clipboard",
            command=self._on_copy,
            bg="#4CAF50",
            fg="#ffffff",
            activebackground="#6fbf73",
            relief="flat",
            padx=12,
            pady=8,
        )
        copy_button.grid(row=0, column=1, padx=(0, 6))
        clear_button = tk.Button(
            buttons_frame,
            text="Clear",
            command=self._on_clear,
            bg="#4CAF50",
            fg="#ffffff",
            activebackground="#6fbf73",
            relief="flat",
            padx=12,
            pady=8,
        )
        clear_button.grid(row=0, column=2)

        self.copied_label = tk.Label(frame, text="", bg="#2b2b2b", fg="#4CAF50", font=("Segoe UI", 9))
        self.copied_label.grid(row=12, column=0, sticky="w", pady=(8, 0))

        self._update_strength_label()

    def _validate_length_entry(self, proposed):
        if proposed == "":
            return True
        if not proposed.isdigit():
            return False
        value = int(proposed)
        return 6 <= value <= 64

    def _on_length_text_change(self, *args):
        text = self.length_text.get()
        if text.isdigit():
            value = int(text)
            if 6 <= value <= 64 and value != self.length.get():
                self.length.set(value)
                self.length_scale.set(value)
                self._update_strength_label()

    def _on_length_scale_change(self, value):
        self.length_text.set(str(int(float(value))))
        self._update_strength_label()

    def _build_pool(self):
        pool = ""
        if self.use_upper.get():
            pool += string.ascii_uppercase
        if self.use_lower.get():
            pool += string.ascii_lowercase
        if self.use_digits.get():
            pool += string.digits
        if self.use_symbols.get():
            pool += string.punctuation
        excluded = set(self.exclusion_text.get())
        pool = "".join(ch for ch in pool if ch not in excluded)
        return pool

    def _generate_password(self, length, enforce_rules=True):
        if length < 6 or length > 64:
            raise ValueError("Password length must be between 6 and 64.")
        pool = self._build_pool()
        if not pool:
            raise ValueError("No characters available after exclusions.")
        required = []
        if enforce_rules:
            if self.enforce_upper.get() and self.use_upper.get():
                upper_chars = [c for c in string.ascii_uppercase if c in pool]
                if not upper_chars:
                    raise ValueError("No uppercase characters available after exclusions.")
                required.append(secrets.choice(upper_chars))
            if self.enforce_lower.get() and self.use_lower.get():
                lower_chars = [c for c in string.ascii_lowercase if c in pool]
                if not lower_chars:
                    raise ValueError("No lowercase characters available after exclusions.")
                required.append(secrets.choice(lower_chars))
            if self.enforce_digits.get() and self.use_digits.get():
                digit_chars = [c for c in string.digits if c in pool]
                if not digit_chars:
                    raise ValueError("No digits available after exclusions.")
                required.append(secrets.choice(digit_chars))
            if self.enforce_symbols.get() and self.use_symbols.get():
                symbol_chars = [c for c in string.punctuation if c in pool]
                if not symbol_chars:
                    raise ValueError("No symbols available after exclusions.")
                required.append(secrets.choice(symbol_chars))
        if not any((self.use_upper.get(), self.use_lower.get(), self.use_digits.get(), self.use_symbols.get())):
            raise ValueError("Select at least one character type.")
        if len(required) > length:
            raise ValueError("Password length is too short for the selected security rules.")
        password_chars = required[:]
        remaining = length - len(password_chars)
        for _ in range(remaining):
            password_chars.append(secrets.choice(pool))
        random.shuffle(password_chars)
        return "".join(password_chars)

    def _on_generate(self):
        try:
            password = self._generate_password(self.length.get(), enforce_rules=True)
            self.password_text.set(password)
            self._update_strength_label()
        except ValueError as error:
            messagebox.showerror("Invalid Input", str(error))

    def _on_copy(self):
        password = self.password_text.get()
        if not password:
            messagebox.showerror("Copy Error", "No password available to copy.")
            return
        pyperclip.copy(password)
        self.copied_label.config(text="Copied!")
        if self.copy_after_id:
            self.after_cancel(self.copy_after_id)
        self.copy_after_id = self.after(2000, lambda: self.copied_label.config(text=""))

    def _on_clear(self):
        self.password_text.set("")
        self.copied_label.config(text="")
        self._update_strength_label()

    def _update_strength_label(self):
        length = self.length.get()
        types = sum((self.use_upper.get(), self.use_lower.get(), self.use_digits.get(), self.use_symbols.get()))
        if length >= 16 and types == 4:
            text = "Very Strong"
            color = "#4CAF50"
        elif length >= 12 and types >= 3:
            text = "Strong"
            color = "#2196F3"
        elif length >= 8 and types >= 2:
            text = "Moderate"
            color = "#FF9800"
        else:
            text = "Weak"
            color = "#F44336"
        self.strength_label.config(text=f"Strength: {text}", fg=color)

    def _center_window(self):
        self.update_idletasks()
        width = self.winfo_width()
        height = self.winfo_height()
        screen_width = self.winfo_screenwidth()
        screen_height = self.winfo_screenheight()
        x = (screen_width // 2) - (width // 2)
        y = (screen_height // 2) - (height // 2)
        self.geometry(f"{width}x{height}+{x}+{y}")


if __name__ == "__main__":
    app = PasswordGeneratorApp()
    app.mainloop()
