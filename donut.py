from manim import *
import numpy as np

class BlackWhiteDonut(ThreeDScene):
    def construct(self):
        # Camera setup
        self.set_camera_orientation(phi=75 * DEGREES, theta=30 * DEGREES)
        
        # Torus parametric function
        def torus(u, v):
            R = 2      # Major radius
            r = 0.7    # Minor radius
            x = (R + r * np.cos(v)) * np.cos(u)
            y = (R + r * np.cos(v)) * np.sin(u)
            z = r * np.sin(v)
            return np.array([x, y, z])
        
        # Create the torus surface
        donut = Surface(
            torus,
            u_range=[0, TAU],
            v_range=[0, TAU],
            resolution=(50, 20),
            fill_opacity=1,
            checkerboard_colors=[BLACK, WHITE]  # black and white checkerboard
        )
        
        # Add donut to the scene
        self.add(donut)
        
        # Rotate camera continuously around the donut
        self.begin_ambient_camera_rotation(rate=0.3)
        self.wait(12)  # duration of rotation
