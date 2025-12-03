import tkinter as tk
from .components.vessel import Vessel
from .components.tap import Tap
from .utils.constants import *

class WaterVesselSim:
    def __init__(self, root):
        self.root = root
        self.root.title("Water Vessel Simulation")
        
        # State
        self.is_filling = False
        
        # UI Setup
        self.setup_ui()
        
        # Components
        self.vessel = Vessel(self.canvas)
        self.tap = Tap(self.canvas)
        
        # Start Loop
        self.update_loop()

    def setup_ui(self):
        self.canvas = tk.Canvas(self.root, width=WIDTH, height=HEIGHT, bg=BG_COLOR)
        self.canvas.pack(pady=10)

        controls_frame = tk.Frame(self.root)
        controls_frame.pack(pady=10)

        self.btn_fill = tk.Button(controls_frame, text="Open Tap", command=self.start_filling, bg="#a8e6cf", width=10)
        self.btn_fill.grid(row=0, column=0, padx=5)

        self.btn_stop = tk.Button(controls_frame, text="Close Tap", command=self.stop_filling, bg="#ff8b94", width=10)
        self.btn_stop.grid(row=0, column=1, padx=5)
        
        self.btn_drain = tk.Button(controls_frame, text="Empty Vessel", command=self.drain_vessel, bg="#dcdcdc", width=10)
        self.btn_drain.grid(row=0, column=2, padx=5)

    def start_filling(self):
        if not self.vessel.is_full():
            self.is_filling = True
            self.tap.open()

    def stop_filling(self):
        self.is_filling = False
        self.tap.close()

    def drain_vessel(self):
        self.stop_filling()
        self.vessel.empty()
        # Update stream to ground if necessary or just reset
        # (Stream is hidden by stop_filling so no visual glitch)

    def update_loop(self):
        if self.is_filling:
            still_filling = self.vessel.fill()
            # Update tap stream to meet water level
            self.tap.update_stream_length(self.vessel.get_water_top_y())
            
            if not still_filling:
                self.stop_filling()
                
        self.root.after(ANIMATION_DELAY, self.update_loop)

def main():
    root = tk.Tk()
    app = WaterVesselSim(root)
    root.mainloop()

if __name__ == "__main__":
    main()

