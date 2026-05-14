import pandas as pd
import tkinter as tk
from tkinter import filedialog, messagebox
import logging

# ---------------- LOGGING ----------------
logging.basicConfig(
    filename="converter.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

# ---------------- CLEAN DATA ----------------
def clean_data(df):
    df.dropna(how="all", inplace=True)
    df.fillna("N/A", inplace=True)
    df.columns = [col.strip() for col in df.columns]
    return df


# ---------------- CONVERT FUNCTION ----------------
def convert_file():
    try:
        file_path = filedialog.askopenfilename(
            filetypes=[("CSV Files", "*.csv")]
        )

        if not file_path:
            return

        df = pd.read_csv(file_path)
        df = clean_data(df)

        save_path = filedialog.asksaveasfilename(
            defaultextension=".xlsx",
            filetypes=[("Excel Files", "*.xlsx")]
        )

        if not save_path:
            return

        df.to_excel(save_path, index=False)

        logging.info(f"Converted: {file_path} → {save_path}")

        messagebox.showinfo("Success", "CSV converted successfully!")

    except Exception as e:
        logging.error(f"Error: {e}")
        messagebox.showerror("Error", str(e))


# ---------------- GUI DESIGN ----------------
root = tk.Tk()
root.title("CSV → Excel Converter")
root.geometry("400x250")
root.resizable(False, False)

# Title
label = tk.Label(root, text="CSV to Excel Converter", font=("Arial", 16, "bold"))
label.pack(pady=30)

# Button
btn = tk.Button(
    root,
    text="Upload CSV & Convert",
    command=convert_file,
    bg="green",
    fg="white",
    font=("Arial", 12),
    padx=10,
    pady=5
)
btn.pack()

# Exit button
exit_btn = tk.Button(
    root,
    text="Exit",
    command=root.quit,
    bg="red",
    fg="white"
)
exit_btn.pack(pady=10)

# Run app
root.mainloop()