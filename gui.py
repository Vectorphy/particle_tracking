import tkinter as tk
from tkinter import ttk, messagebox
import csv
import os
from collections import defaultdict
import numpy as np
from matplotlib.figure import Figure
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg

from simulator.simulation import run_simulation, setup_output_directory
from simulator.config import load_config

class App(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Particle Detector Simulator")
        self.geometry("1200x800")
        self.output_dir = 'data/simulation_output'
        self.hits_file = os.path.join(self.output_dir, 'hits.csv')
        self.truth_file = os.path.join(self.output_dir, 'truth.csv')

        # Create main frames
        self.config_frame = ttk.LabelFrame(self, text="Configuration")
        self.config_frame.grid(row=0, column=0, padx=10, pady=10, sticky="nsew")

        self.plot_frame = ttk.LabelFrame(self, text="Plot")
        self.plot_frame.grid(row=0, column=1, rowspan=2, padx=10, pady=10, sticky="nsew")

        self.control_frame = ttk.LabelFrame(self, text="Controls")
        self.control_frame.grid(row=1, column=0, padx=10, pady=10, sticky="nsew")

        self.grid_columnconfigure(1, weight=1)
        self.grid_rowconfigure(0, weight=1)

        self.config_widgets = {}
        self.load_config_and_create_widgets()
        self.create_control_widgets()
        self.create_plot_canvas()

    def load_config_and_create_widgets(self):
        self.config = load_config('simulator_config.yaml')
        self.original_config = self.config.copy()

        row = 0
        for key, value in self.config.items():
            if key == 'particle_types': continue

            label = ttk.Label(self.config_frame, text=f"{key.replace('_', ' ').title()}:")
            label.grid(row=row, column=0, padx=5, pady=2, sticky='w')

            if isinstance(value, list):
                if len(value) == 2 and all(isinstance(i, (int, float)) for i in value):
                    entry_frame = ttk.Frame(self.config_frame)
                    entry_frame.grid(row=row, column=1, padx=5, pady=2, sticky='ew')
                    entry1 = ttk.Entry(entry_frame, width=8)
                    entry1.insert(0, str(value[0]))
                    entry1.pack(side='left', expand=True, fill='x')
                    ttk.Label(entry_frame, text=" to ").pack(side='left')
                    entry2 = ttk.Entry(entry_frame, width=8)
                    entry2.insert(0, str(value[1]))
                    entry2.pack(side='left', expand=True, fill='x')
                    self.config_widgets[key] = (entry1, entry2)
                else:
                    entry = ttk.Entry(self.config_frame, width=30)
                    entry.insert(0, ", ".join(map(str, value)))
                    entry.grid(row=row, column=1, padx=5, pady=2, sticky='ew')
                    self.config_widgets[key] = entry
            else:
                entry = ttk.Entry(self.config_frame, width=10)
                entry.insert(0, str(value))
                entry.grid(row=row, column=1, padx=5, pady=2, sticky='ew')
                self.config_widgets[key] = entry
            row += 1

        self.config_frame.grid_columnconfigure(1, weight=1)

    def get_config_from_gui(self):
        gui_config = self.original_config.copy()
        for key, widget in self.config_widgets.items():
            try:
                if isinstance(widget, tuple):
                    val1, val2 = float(widget[0].get()), float(widget[1].get())
                    gui_config[key] = [val1, val2] if key != 'particles_per_event_range' else [int(val1), int(val2)]
                elif key == 'detector_layers_radii':
                    gui_config[key] = sorted([float(r.strip()) for r in widget.get().split(',')])
                elif key == 'num_events':
                    gui_config[key] = int(widget.get())
                else:
                    gui_config[key] = float(widget.get())
            except (ValueError, TypeError):
                messagebox.showerror("Invalid Input", f"Invalid value for {key}.")
                return None
        return gui_config

    def run_simulation_from_gui(self):
        config = self.get_config_from_gui()
        if config:
            try:
                setup_output_directory(self.output_dir)
                run_simulation(config, self.output_dir)
                messagebox.showinfo("Simulation Complete", "Simulation finished. You can now visualize the data.")
                self.load_and_visualize_data()
            except Exception as e:
                messagebox.showerror("Simulation Error", f"An error occurred: {e}")

    def create_control_widgets(self):
        run_button = ttk.Button(self.control_frame, text="Run Simulation", command=self.run_simulation_from_gui)
        run_button.pack(pady=10, padx=10, fill='x')
        load_button = ttk.Button(self.control_frame, text="Load and Visualize Data", command=self.load_and_visualize_data)
        load_button.pack(pady=10, padx=10, fill='x')

    def create_plot_canvas(self):
        fig = Figure(figsize=(8, 8))
        self.ax = fig.add_subplot(111, projection='3d')
        self.canvas = FigureCanvasTkAgg(fig, master=self.plot_frame)
        self.canvas.get_tk_widget().pack(side=tk.TOP, fill=tk.BOTH, expand=1)
        self.reset_plot()

    def reset_plot(self):
        self.ax.clear()
        self.ax.set_xlabel("X (m)")
        self.ax.set_ylabel("Y (m)")
        self.ax.set_zlabel("Z (m)")
        self.ax.set_title("Particle Detector Simulation")
        self.canvas.draw()

    def draw_detector_cylinders(self, radii):
        z = np.linspace(-2, 2, 50)
        for r in radii:
            x = r * np.cos(np.linspace(0, 2 * np.pi, 100))
            y = r * np.sin(np.linspace(0, 2 * np.pi, 100))
            x_grid, z_grid = np.meshgrid(x, z)
            y_grid, _ = np.meshgrid(y, z)
            self.ax.plot_wireframe(x_grid, y_grid, z_grid, color='gray', alpha=0.2, linewidth=0.5)

    def load_and_visualize_data(self):
        if not os.path.exists(self.hits_file) or not os.path.exists(self.truth_file):
            messagebox.showwarning("No Data", "Simulation data not found. Please run a simulation first.")
            return

        self.reset_plot()
        config = self.get_config_from_gui()
        if config:
            self.draw_detector_cylinders(config['detector_layers_radii'])

        try:
            with open(self.hits_file, 'r') as f:
                hits = list(csv.DictReader(f))
            with open(self.truth_file, 'r') as f:
                truth = list(csv.DictReader(f))

            # Convert numeric strings to floats/ints
            for h in hits:
                h['hit_id'] = int(h['hit_id'])
                h['x'], h['y'], h['z'] = float(h['x']), float(h['y']), float(h['z'])
            for t in truth:
                t['track_id'], t['hit_id'] = int(t['track_id']), int(t['hit_id'])

            # Group hits by track_id
            truth_map = {t['hit_id']: t['track_id'] for t in truth}
            tracks = defaultdict(list)
            for hit in hits:
                track_id = truth_map.get(hit['hit_id'])
                if track_id:
                    tracks[track_id].append(hit)

            # Plot hits and tracks
            for track_id, track_hits in tracks.items():
                track_hits.sort(key=lambda h: h['z'])
                x = [h['x'] for h in track_hits]
                y = [h['y'] for h in track_hits]
                z = [h['z'] for h in track_hits]
                self.ax.scatter(x, y, z, s=10)
                self.ax.plot(x, y, z, linewidth=0.8)

            self.canvas.draw()

        except (IOError, KeyError, ValueError) as e:
            messagebox.showerror("Data Error", f"Failed to read or parse simulation data: {e}")

if __name__ == "__main__":
    try:
        app = App()
        app.mainloop()
    except tk.TclError as e:
        print(f"Failed to start GUI: {e}")
        print("This might be because you are running in an environment without a display.")
