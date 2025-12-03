import tkinter as tk
from ..utils.constants import *

class Vessel:
    def __init__(self, canvas):
        self.canvas = canvas
        self.water_level = 0
        self.water_id = None
        self.draw_vessel()
        self.draw_water()

    def draw_vessel(self):
        """Draws the 3 lines representing the vessel"""
        # Left Wall
        self.canvas.create_line(
            VESSEL_X, VESSEL_Y, 
            VESSEL_X, VESSEL_Y + VESSEL_HEIGHT, 
            width=WALL_THICKNESS, fill=VESSEL_COLOR, capstyle=tk.ROUND
        )
        # Bottom Wall
        self.canvas.create_line(
            VESSEL_X, VESSEL_Y + VESSEL_HEIGHT, 
            VESSEL_X + VESSEL_WIDTH, VESSEL_Y + VESSEL_HEIGHT, 
            width=WALL_THICKNESS, fill=VESSEL_COLOR, capstyle=tk.ROUND
        )
        # Right Wall
        self.canvas.create_line(
            VESSEL_X + VESSEL_WIDTH, VESSEL_Y + VESSEL_HEIGHT, 
            VESSEL_X + VESSEL_WIDTH, VESSEL_Y, 
            width=WALL_THICKNESS, fill=VESSEL_COLOR, capstyle=tk.ROUND
        )

    def draw_water(self):
        """Initializes the water rectangle"""
        bottom_y = VESSEL_Y + VESSEL_HEIGHT - (WALL_THICKNESS // 2)
        self.water_id = self.canvas.create_rectangle(
            VESSEL_X + WALL_THICKNESS,     # x1
            bottom_y,                                # y1 (starts at bottom)
            VESSEL_X + VESSEL_WIDTH - WALL_THICKNESS, # x2
            bottom_y,                                # y2
            fill=WATER_COLOR, outline=""
        )

    def fill(self):
        """Increases water level if not full"""
        if self.water_level < MAX_WATER_LEVEL:
            self.water_level += FILL_SPEED
            self.redraw_water()
            return True # Still filling
        return False # Full

    def empty(self):
        """Resets water level"""
        self.water_level = 0
        self.redraw_water()

    def is_full(self):
        return self.water_level >= MAX_WATER_LEVEL

    def get_water_top_y(self):
        """Returns the y-coordinate of the top of the water"""
        bottom_y = VESSEL_Y + VESSEL_HEIGHT - (WALL_THICKNESS // 2)
        return bottom_y - self.water_level

    def redraw_water(self):
        """Update visual representation of water based on level"""
        bottom_y = VESSEL_Y + VESSEL_HEIGHT - (WALL_THICKNESS // 2)
        current_top_y = self.get_water_top_y()
        
        self.canvas.coords(
            self.water_id,
            VESSEL_X + WALL_THICKNESS,     # x1
            current_top_y,                           # y1
            VESSEL_X + VESSEL_WIDTH - WALL_THICKNESS, # x2
            bottom_y                                 # y2
        )

