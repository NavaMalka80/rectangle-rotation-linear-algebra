"""
main.py
=======
Main program for rectangle rotation animation with interactive controls.
Features: Play/Pause button, English interface, fixed vector scaling.
"""

import sys
import math
import matplotlib.pyplot as plt
import matplotlib.widgets as widgets
import numpy as np

from linear_algebra import create_rotation_matrix, rotate_rectangle
from rectangle_data import INITIAL_RECTANGLE_CORNERS, ROTATION_SETTINGS
from visualization import close_animation

class RotationController:
    """Controller for interactive rectangle rotation animation"""
    
    def __init__(self):
        self.angle = 0
        self.is_playing = False
        self.step_size = ROTATION_SETTINGS['step_size']
        self.animation_speed = ROTATION_SETTINGS['animation_speed']
        
        # Setup figure with fixed aspect ratio
        self.fig = plt.figure(figsize=(12, 8))
        
        # Main plot area
        self.ax_main = plt.subplot2grid((6, 4), (0, 0), colspan=4, rowspan=5)
        
        # Control buttons area
        self.ax_button = plt.subplot2grid((6, 4), (5, 0), colspan=1)
        self.ax_reset = plt.subplot2grid((6, 4), (5, 1), colspan=1)
        self.ax_speed = plt.subplot2grid((6, 4), (5, 2), colspan=2)
        
        # Create buttons
        self.play_button = widgets.Button(self.ax_button, 'Play', color='lightgreen')
        self.reset_button = widgets.Button(self.ax_reset, 'Reset', color='lightcoral')
        
        # Speed slider
        self.speed_slider = widgets.Slider(self.ax_speed, 'Speed', 0.01, 0.5, 
                                         valinit=self.animation_speed, valfmt='%.2f')
        
        # Connect events
        self.play_button.on_clicked(self.toggle_animation)
        self.reset_button.on_clicked(self.reset_animation)
        self.speed_slider.on_changed(self.update_speed)
        
        # Timer for animation
        self.timer = None
        
        # Initialize display
        self.update_display()
        
    def toggle_animation(self, event):
        """Toggle play/pause state"""
        if self.is_playing:
            self.pause_animation()
        else:
            self.start_animation()
    
    def start_animation(self):
        """Start the animation"""
        self.is_playing = True
        self.play_button.label.set_text('Pause')
        self.play_button.color = 'lightcoral'
        
        # Start timer
        if self.timer:
            self.timer.stop()
        self.timer = self.fig.canvas.new_timer(interval=int(self.animation_speed * 1000))
        self.timer.add_callback(self.animate_step)
        self.timer.start()
        
        print("Animation started")
    
    def pause_animation(self):
        """Pause the animation"""
        self.is_playing = False
        self.play_button.label.set_text('Play')
        self.play_button.color = 'lightgreen'
        
        if self.timer:
            self.timer.stop()
        
        print("Animation paused")
    
    def reset_animation(self, event):
        """Reset animation to start"""
        self.pause_animation()
        self.angle = 0
        self.update_display()
        print("Animation reset")
    
    def update_speed(self, val):
        """Update animation speed"""
        self.animation_speed = self.speed_slider.val
        
        if self.is_playing:
            self.pause_animation()
            self.start_animation()
    
    def animate_step(self):
        """Single animation step"""
        self.angle += self.step_size
        if self.angle >= 360:
            self.angle = 0
        
        self.update_display()
    
    def update_display(self):
        """Update the main display"""
        self.ax_main.clear()
        
        # Fixed plot limits to prevent scaling
        self.ax_main.set_xlim(-4.5, 4.5)
        self.ax_main.set_ylim(-4.5, 4.5)
        self.ax_main.set_aspect('equal', adjustable='box')
        self.ax_main.grid(True, alpha=0.3)
        
        # Title and labels in English
        title = f'Rectangle Rotation - Angle: {self.angle:.1f}° | Radians: {self.angle * math.pi / 180:.3f}'
        self.ax_main.set_title(title, fontsize=14, pad=20)
        self.ax_main.set_xlabel('X-axis', fontsize=12)
        self.ax_main.set_ylabel('Y-axis', fontsize=12)
        
        # Rotate rectangle
        rotated_corners = rotate_rectangle(INITIAL_RECTANGLE_CORNERS, self.angle)
        
        # Draw rectangle with fixed line width and point size
        x_coords = [corner[0] for corner in rotated_corners] + [rotated_corners[0][0]]
        y_coords = [corner[1] for corner in rotated_corners] + [rotated_corners[0][1]]
        
        # Rectangle outline - fixed line width
        self.ax_main.plot(x_coords, y_coords, color='gray', linewidth=2, 
                         label='Rectangle edges')
        
        # Corner points - fixed size
        self.ax_main.scatter(x_coords[:-1], y_coords[:-1], color='red', s=80, 
                           zorder=5, label='Corner points')
        
        # Coordinate system
        self.ax_main.axhline(y=0, color='black', linewidth=0.8, alpha=0.7)
        self.ax_main.axvline(x=0, color='black', linewidth=0.8, alpha=0.7)
        
        # Center point - fixed size
        self.ax_main.scatter([0], [0], color='blue', s=60, marker='+', 
                           linewidth=3, label='Center')
        
        # Add corner labels
        for i, (x, y) in enumerate(zip(x_coords[:-1], y_coords[:-1])):
            self.ax_main.annotate(f'{i+1}', (x, y), xytext=(8, 8), 
                                textcoords='offset points', fontsize=10, 
                                fontweight='bold', color='darkred')
        
        # Legend
        self.ax_main.legend(loc='upper right', bbox_to_anchor=(1, 1))
        
        # Rotation matrix display
        matrix = create_rotation_matrix(self.angle)
        matrix_text = f'Rotation Matrix:\n[{matrix[0,0]:6.3f}  {matrix[0,1]:6.3f}]\n[{matrix[1,0]:6.3f}  {matrix[1,1]:6.3f}]'
        self.ax_main.text(0.02, 0.98, matrix_text, transform=self.ax_main.transAxes, 
                         va='top', bbox=dict(boxstyle="round,pad=0.4", 
                         facecolor="lightyellow", alpha=0.8),
                         fontsize=9, family='monospace')
        
        # Status info
        status = f"Status: {'Playing' if self.is_playing else 'Paused'}"
        self.ax_main.text(0.02, 0.02, status, transform=self.ax_main.transAxes, 
                         bbox=dict(boxstyle="round,pad=0.3", 
                         facecolor="lightgreen" if self.is_playing else "lightgray"),
                         fontsize=10)
        
        # Refresh display
        self.fig.canvas.draw()
    
    def cleanup(self):
        """Clean shutdown"""
        if self.timer:
            self.timer.stop()
        plt.close(self.fig)
        print("Controller cleaned up")

def demo_rotation_matrices():
    """Demonstrate rotation matrix principles"""
    print("\n" + "="*50)
    print("Rotation Matrix Demonstration")
    print("="*50)
    
    special_angles = [0, 30, 45, 60, 90, 180, 270]
    
    for angle in special_angles:
        matrix = create_rotation_matrix(angle)
        print(f"\nRotation Matrix for {angle}°:")
        print(f"| {matrix[0,0]:8.3f}  {matrix[0,1]:8.3f} |")
        print(f"| {matrix[1,0]:8.3f}  {matrix[1,1]:8.3f} |")
        print(f"Determinant: {np.linalg.det(matrix):.3f}")
    
    test_point = np.array([1, 0])
    rotated_90 = rotate_rectangle([test_point], 90)[0]
    print(f"\nExample: Point (1,0) rotated 90° = ({rotated_90[0]:.3f}, {rotated_90[1]:.3f})")

def main():
    """Main program entry point"""
    print("Rectangle Rotation - Linear Algebra Demonstration")
    print("="*60)
    print("Features:")
    print("• Interactive play/pause controls")
    print("• Real-time rotation matrix display")
    print("• Fixed vector scaling")
    print("• Linear algebra visualization")
    print("="*60)
    
    while True:
        print("\nOptions:")
        print("1. Show rotation matrix demo")
        print("2. Run interactive animation")
        print("3. Exit")
        
        try:
            choice = input("Choose option (1-3): ").strip()
            
            if choice == '1':
                demo_rotation_matrices()
                
            elif choice == '2':
                print("\nStarting interactive animation...")
                print("Use the Play/Pause button to control animation")
                print("Close the window when done")
                
                controller = RotationController()
                
                try:
                    plt.show()
                except KeyboardInterrupt:
                    print("\nAnimation interrupted by user")
                finally:
                    controller.cleanup()
                    
            elif choice == '3':
                print("Goodbye!")
                break
                
            else:
                print("Invalid choice, try again")
                
        except KeyboardInterrupt:
            print("\nProgram interrupted by user")
            break
        except Exception as e:
            print(f"Error: {e}")

if __name__ == "__main__":
    try:
        main()
    finally:
        plt.close('all')
        print("Program terminated safely")
        