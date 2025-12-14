import tkinter as tk
from tkinter import messagebox
import joblib
import pandas as pd
import os
from PIL import Image, ImageTk

# Import graph function
from analysis_graphs import show_tv_sales_graph


# -----------------------------
# SAFE MODEL LOADING
# -----------------------------
MODEL_PATH = "model/sales_model.pkl"

if not os.path.exists(MODEL_PATH):
    messagebox.showerror(
        "Model Error",
        "Trained model not found.\nPlease train the model first."
    )
    model = None
else:
    try:
        model = joblib.load(MODEL_PATH)
    except Exception as e:
        messagebox.showerror(
            "Model Error",
            f"Error loading model:\n{e}"
        )
        model = None


# -----------------------------
# CREATE MAIN WINDOW
# -----------------------------
root = tk.Tk()
root.title("Sales Prediction System")
root.resizable(False, False)

# Window size
WIDTH = 400
HEIGHT = 420
root.geometry(f"{WIDTH}x{HEIGHT}")


# -----------------------------
# BACKGROUND IMAGE
# -----------------------------
# IMPORTANT: keep reference to bg_photo
bg_image = Image.open("assets/background.jpg")
bg_image = bg_image.resize((WIDTH, HEIGHT))
bg_photo = ImageTk.PhotoImage(bg_image)

canvas = tk.Canvas(root, width=WIDTH, height=HEIGHT)
canvas.pack(fill="both", expand=True)

canvas.create_image(0, 0, image=bg_photo, anchor="nw")


# -----------------------------
# TITLE
# -----------------------------
canvas.create_text(
    200, 35,
    text="Sales Prediction System",
    font=("Arial",20, "bold"),
    fill="#C2185B"
)


# -----------------------------
# INPUT FIELDS
# -----------------------------
tv_label = tk.Label(root, text="TV Advertising Budget", bg="white",font=("Arial", 11, "bold"))
canvas.create_window(200, 70, window=tv_label)

tv_entry = tk.Entry(root)
canvas.create_window(200, 95, window=tv_entry)

radio_label = tk.Label(root, text="Radio Advertising Budget", bg="white",font=("Arial", 11, "bold"))
canvas.create_window(200, 125, window=radio_label)

radio_entry = tk.Entry(root)
canvas.create_window(200, 150, window=radio_entry)

news_label = tk.Label(root, text="Newspaper Advertising Budget", bg="white",font=("Arial", 11, "bold"))
canvas.create_window(200, 180, window=news_label)

news_entry = tk.Entry(root)
canvas.create_window(200, 205, window=news_entry)


# -----------------------------
# PREDICTION FUNCTION
# -----------------------------
def predict_sales():
    if model is None:
        messagebox.showerror(
            "Model Error",
            "Model is not loaded. Please train the model first."
        )
        return

    if not tv_entry.get() or not radio_entry.get() or not news_entry.get():
        messagebox.showerror(
            "Input Error",
            "Please fill all input fields."
        )
        return

    try:
        tv = float(tv_entry.get())
        radio = float(radio_entry.get())
        news = float(news_entry.get())

        if tv < 0 or radio < 0 or news < 0:
            messagebox.showerror(
                "Input Error",
                "Advertising budgets cannot be negative."
            )
            return

        input_data = pd.DataFrame(
            [[tv, radio, news]],
            columns=["TV", "Radio", "Newspaper"]
        )

        prediction = model.predict(input_data)[0]

        result_label.config(
            text=f"Predicted Sales: {prediction:.2f}",
            fg="red"
        )

    except ValueError:
        messagebox.showerror(
            "Input Error",
            "Please enter valid numeric values."
        )
    except Exception as e:
        messagebox.showerror(
            "Prediction Error",
            f"An error occurred:\n{e}"
        )


# -----------------------------
# BUTTONS
# -----------------------------
predict_btn = tk.Button(
    root,
    text="Predict Sales",
    command=predict_sales,
    bg="#4CAF50",
    fg="white",
    width=22,
    font=("Arial", 11, "bold")
)
canvas.create_window(200, 255, window=predict_btn)

graph_btn = tk.Button(
    root,
    text="Show TV vs Sales Graph",
    command=show_tv_sales_graph,
    bg="#2196F3",
    fg="white",
    width=22,
    font=("Arial", 11, "bold")
)
canvas.create_window(200, 295, window=graph_btn)


# -----------------------------
# RESULT LABEL
# -----------------------------
result_label = tk.Label(root, text="", font=("Arial", 13, "bold"), bg="white")
canvas.create_window(200, 335, window=result_label)


# -----------------------------
# RUN APPLICATION
# -----------------------------
root.mainloop()
