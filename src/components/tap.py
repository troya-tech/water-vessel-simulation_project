import tkinter as tk
from ..utils.constants import *

class Tap:
    def __init__(self, canvas):
        self.canvas = canvas
        self.stream_id = None
        self.draw()

    def draw(self):
        """Draws the tap visual elements"""
        tap_x = VESSEL_X + (VESSEL_WIDTH // 2)
        tap_y = VESSEL_Y - 30
        
        # Pipe
        self.canvas.create_line(tap_x, tap_y - 20, tap_x, tap_y, width=8, fill="gray")
        # Spout
        self.canvas.create_line(tap_x - 10, tap_y, tap_x + 20, tap_y, width=8, fill="gray")
        self.canvas.create_line(tap_x + 20, tap_y, tap_x + 20, tap_y + 10, width=6, fill="gray")

        # Flowing stream (The water falling from tap) - Initially hidden
        self.stream_id = self.canvas.create_line(
            tap_x + 20, tap_y + 10,
            tap_x + 20, VESSEL_Y + VESSEL_HEIGHT,
            width=4, fill=WATER_COLOR, state='hidden'
        )

    def open(self):
        """Show the water stream"""
        self.canvas.itemconfig(self.stream_id, state='normal')

    def close(self):
        """Hide the water stream"""
        self.canvas.itemconfig(self.stream_id, state='hidden')

    def update_stream_length(self, water_top_y):
        """Update the length of the falling stream to touch the water surface"""
        stream_coords = self.canvas.coords(self.stream_id)
        # stream_coords is [x1, y1, x2, y2]
        # We only update y2 (the bottom of the stream)
        if stream_coords:
            self.canvas.coords(
                self.stream_id, 
                stream_coords[0], stream_coords[1], 
                stream_coords[2], water_top_y
            )

