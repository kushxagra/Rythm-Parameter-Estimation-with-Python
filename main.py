import tkinter as tk
from tkinter import ttk
import numpy as np
from matplotlib.figure import Figure
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg

# Import our custom modules
from model import GoodwinOscillator
from data_loader import DataLoader

class App:
    def __init__(self, root):
        self.root = root
        self.root.title("Circadian Model Fitter")
        self.root.geometry("1100x700")

        # Initialize Logic Modules
        self.model = GoodwinOscillator()
        self.loader = DataLoader()
        self.dataset = None

        self.setup_ui()

    def setup_ui(self):
        # --- Left Panel: Controls ---
        control_panel = ttk.Frame(self.root, padding=20)
        control_panel.pack(side=tk.LEFT, fill=tk.Y)

        ttk.Label(control_panel, text="Model Controls", font=("Arial", 16, "bold")).pack(pady=(0, 20))

        # 1. Data Loading Button
        self.btn_load = ttk.Button(control_panel, text="📂 Import Dataset (.csv)", command=self.load_data)
        self.btn_load.pack(fill=tk.X, pady=10)

        ttk.Separator(control_panel, orient='horizontal').pack(fill=tk.X, pady=20)

        # 2. Sliders
        ttk.Label(control_panel, text="Synthesis Rate (k1)").pack(anchor="w")
        self.var_k1 = tk.DoubleVar(value=0.5)
        scale_k1 = ttk.Scale(control_panel, from_=0.1, to=5.0, variable=self.var_k1, command=self.update_graph)
        scale_k1.pack(fill=tk.X, pady=5)

        ttk.Label(control_panel, text="Inhibition Strength (n)").pack(anchor="w", pady=(15, 0))
        self.var_n = tk.DoubleVar(value=9.0)
        scale_n = ttk.Scale(control_panel, from_=2.0, to=12.0, variable=self.var_n, command=self.update_graph)
        scale_n.pack(fill=tk.X, pady=5)

        # Instructions
        info = ("Instructions:\n"
                "1. Load the sample CSV.\n"
                "2. Adjust sliders until the\n"
                "   Blue Line matches the\n"
                "   Red Dots.")
        ttk.Label(control_panel, text=info, foreground="#555").pack(pady=30)

        # --- Right Panel: Graph ---
        graph_panel = ttk.Frame(self.root)
        graph_panel.pack(side=tk.RIGHT, fill=tk.BOTH, expand=True)

        self.fig = Figure(figsize=(8, 6), dpi=100)
        self.ax = self.fig.add_subplot(111)
        self.canvas = FigureCanvasTkAgg(self.fig, master=graph_panel)
        self.canvas.get_tk_widget().pack(fill=tk.BOTH, expand=True)

        # Draw initial empty graph
        self.update_graph()

    def load_data(self):
        data = self.loader.load_csv()
        if data is not None:
            self.dataset = data
            self.update_graph()

    def update_graph(self, event=None):
        self.ax.clear()
        
        # 1. Plot Dataset (if loaded)
        if self.dataset is not None:
            self.ax.scatter(
                self.dataset['Time'], 
                self.dataset['Protein_Level'], 
                color='red', 
                label='Experimental Data',
                alpha=0.6,
                s=20
            )
            # Use dataset's max time for simulation range
            max_time = self.dataset['Time'].max()
        else:
            max_time = 100 # Default if no data loaded

        # 2. Run Simulation
        t_sim = np.linspace(0, max_time, 500)
        k1_val = self.var_k1.get()
        n_val = self.var_n.get()
        
        protein_sim = self.model.run_simulation(k1_val, n_val, t_sim)

        # 3. Plot Simulation
        self.ax.plot(t_sim, protein_sim, label='Model Prediction', color='blue', linewidth=2)

        # Styling
        self.ax.set_title("Model Fitting: Simulation vs Data")
        self.ax.set_xlabel("Time (Hours)")
        self.ax.set_ylabel("Protein Concentration")
        self.ax.legend()
        self.ax.grid(True, alpha=0.3)
        
        self.canvas.draw()

if __name__ == "__main__":
    root = tk.Tk()
    app = App(root)
    root.mainloop()