import csv
import tkinter as tk
from tkinter import messagebox

with open("chainsaw_data_100_rows.csv") as f:
    reader = csv.DictReader(f)

    for row in reader:
        noise = int(row["noise"])
        vibration = int(row["vibration"])
        chainsaw = row["chainsaw"].upper()

        score = (noise / 50) + (vibration / 20)

        if chainsaw == "TRUE":
            score = score + 3

        if score < 3:
            risk = "Low"
        elif score < 6:
            risk = "Medium"
        elif score < 9:
            risk = "High"
        else:
            risk = "Danger"

        print(noise, vibration, chainsaw, risk)

        if risk == "Danger":
            root = tk.Tk()
            root.withdraw()
            messagebox.showwarning("Warning", "CALL THE POLICE - CHAINSAW DETECTED!")
            root.destroy()