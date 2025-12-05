import pandas as pd
import tkinter as tk
from tkinter import filedialog, messagebox

class DataLoader:
    def __init__(self):
        self.data = None
        self.filepath = None

    def load_csv(self):
        """
        Opens a file dialog to select a CSV.
        Expected format: Two columns, 'Time' and 'Protein_Level'.
        """
        file_path = filedialog.askopenfilename(
            title="Select Circadian Dataset",
            filetypes=[("CSV files", "*.csv")]
        )

        if not file_path:
            return None

        try:
            df = pd.read_csv(file_path)
            
            # Basic validation
            if 'Time' not in df.columns or 'Protein_Level' not in df.columns:
                raise ValueError("CSV must have 'Time' and 'Protein_Level' columns.")
            
            self.data = df
            self.filepath = file_path
            return self.data
            
        except Exception as e:
            messagebox.showerror("Error Loading Data", str(e))
            return None

    def get_data(self):
        return self.data