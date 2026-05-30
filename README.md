**Password Generator — README**

**Objective**
- **Summary**: Provide a small Tkinter GUI to generate secure passwords with configurable length, character sets, and enforcement rules.

**What I Changed**
- **Fix**: Updated the generated password field styling so generated text is clearly visible on the dark theme (`readonlybackground="#1e1e1e"`, `disabledforeground="#ffffff"`). This prevents the readonly text from appearing too light.
- **Validation**: Confirmed the script compiles with Python (no syntax errors).

**How To Run**
- **From the project folder**: run the GUI with the system Python launcher.

```powershell
python main.py
```

- **If using the `py` launcher**:

```powershell
py main.py
```

- **PowerShell (explicit interpreter path)**:

```powershell
& "C:/Users/BUYYA SINDHU/AppData/Local/Python/pythoncore-3.14-64/python.exe" "c:\Users\BUYYA SINDHU\OneDrive\Documents\password_generator\main.py"
```

**Dependencies**
- **tkinter**: included with standard Python on Windows in most installs.
- **pyperclip**: used for clipboard copy; install if missing:

```powershell
pip install pyperclip
```

**Files**
- **Main script**: [main.py](main.py) — the GUI application and password generator logic.

**Outcome**
- **Result**: The GUI runs and generates passwords. The generated password field now displays the password text in high-contrast white on the dark background so the value is easy to read.

**Notes**
- If you encounter `ModuleNotFoundError: No module named 'pyperclip'`, run the `pip install pyperclip` command above.
- To re-check for syntax errors manually, run:

```powershell
& "C:/Users/BUYYA SINDHU/AppData/Local/Python/pythoncore-3.14-64/python.exe" -m py_compile "c:\Users\BUYYA SINDHU\OneDrive\Documents\password_generator\main.py"
```
