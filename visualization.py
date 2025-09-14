"""
visualization.py
===============
Display and visualization functions for geometric animations.
Contains drawing functions, plot styling, and animation utilities.
"""

import matplotlib.pyplot as plt
import numpy as np
from rectangle_data import COLORS, PLOT_SETTINGS

def setup_plot():
    """Initialize plot with basic settings"""
    plt.figure(figsize=PLOT_SETTINGS['figure_size'])
    plt.ion()

def draw_rectangle(corners, angle, show_details=True):
    """Draw rectangle with corners and connecting lines"""
    plt.clf()
    
    plt.xlim(PLOT_SETTINGS['x_limits'])
    plt.ylim(PLOT_SETTINGS['y_limits'])
    plt.grid(True, alpha=0.3)
    plt.axis('equal')
    
    title = f'Rectangle Rotation - Angle: {angle:.1f}°'
    if show_details:
        title += f' | Radians: {angle * np.pi / 180:.3f}'
    
    plt.title(title, fontsize=PLOT_SETTINGS['title_font_size'], pad=20)
    plt.xlabel('X-axis', fontsize=PLOT_SETTINGS['label_font_size'])
    plt.ylabel('Y-axis', fontsize=PLOT_SETTINGS['label_font_size'])
    
    x_coords = [corner[0] for corner in corners]
    y_coords = [corner[1] for corner in corners]
    
    x_coords.append(x_coords[0])
    y_coords.append(y_coords[0])
    
    plt.plot(x_coords, y_coords, 
             color=COLORS['line_color'], 
             linewidth=PLOT_SETTINGS['line_width'], 
             label='Rectangle edges')
    
    plt.scatter(x_coords[:-1], y_coords[:-1], 
                color=COLORS['corner_color'], 
                s=PLOT_SETTINGS['corner_size'], 
                zorder=5, 
                label='Corner points')
    
    if show_details:
        for i, (x, y) in enumerate(zip(x_coords[:-1], y_coords[:-1])):
            plt.annotate(f'{i+1}', (x, y), xytext=(5, 5), textcoords='offset points',
                        fontsize=10, fontweight='bold', color=COLORS['text_color'])
    
    plt.axhline(y=0, color=COLORS['axis_color'], linewidth=0.5)
    plt.axvline(x=0, color=COLORS['axis_color'], linewidth=0.5)
    plt.scatter([0], [0], color=COLORS['center_color'], 
                s=50, marker='+', label='Center', linewidth=3)
    
    if show_details:
        plt.legend()

def draw_coordinate_system():
    """Draw detailed coordinate system"""
    plt.axhline(y=0, color='black', linewidth=1, alpha=0.8)
    plt.axvline(x=0, color='black', linewidth=1, alpha=0.8)
    
    for i in range(-4, 5):
        if i != 0:
            plt.plot(i, 0, 'ko', markersize=3)
            plt.plot(0, i, 'ko', markersize=3)
            plt.text(i, -0.2, str(i), ha='center', fontsize=8)
            plt.text(-0.2, i, str(i), va='center', fontsize=8)

def create_animation_frame(corners, angle, frame_number, total_frames):
    """Create single animation frame"""
    draw_rectangle(corners, angle, show_details=True)
    
    progress = (frame_number / total_frames) * 100
    status_text = f'Frame: {frame_number}/{total_frames} | Progress: {progress:.1f}%'
    plt.figtext(0.02, 0.02, status_text, fontsize=8, 
                bbox=dict(boxstyle="round,pad=0.3", facecolor="lightgray"))
    
    plt.draw()
    plt.pause(PLOT_SETTINGS['animation_delay'])

def draw_rotation_trail(trail_points, current_corner_index=0):
    """Draw rotation trail for specific corner"""
    if len(trail_points) > 1:
        x_trail = [point[current_corner_index][0] for point in trail_points]
        y_trail = [point[current_corner_index][1] for point in trail_points]
        
        plt.plot(x_trail, y_trail, 
                color=COLORS['trail_color'], 
                linewidth=1, 
                alpha=0.6, 
                linestyle='--', 
                label=f'Corner {current_corner_index + 1} trail')

def show_rotation_vectors(corners, center_point=None):
    """Display vectors from center to each corner"""
    if center_point is None:
        center_point = np.array([0, 0])
    
    for i, corner in enumerate(corners):
        dx = corner[0] - center_point[0]
        dy = corner[1] - center_point[1]
        
        plt.arrow(center_point[0], center_point[1], dx, dy,
                 head_width=0.1, head_length=0.1,
                 fc=COLORS['vector_color'], ec=COLORS['vector_color'],
                 alpha=0.5, length_includes_head=True)

def display_matrix_info(rotation_matrix, angle):
    """Display rotation matrix information on plot"""
    matrix_text = f'Rotation Matrix ({angle:.1f}°):\n'
    matrix_text += f'[{rotation_matrix[0,0]:6.3f}  {rotation_matrix[0,1]:6.3f}]\n'
    matrix_text += f'[{rotation_matrix[1,0]:6.3f}  {rotation_matrix[1,1]:6.3f}]'
    
    plt.figtext(0.78, 0.85, matrix_text, fontsize=9, 
                bbox=dict(boxstyle="round,pad=0.5", 
                         facecolor="lightyellow",
                         edgecolor="gray"))

def save_frame(filename, dpi=100):
    """Save current frame as image file"""
    plt.savefig(filename, dpi=dpi, bbox_inches='tight')
    print(f"Frame saved: {filename}")

def close_animation():
    """Close animation cleanly"""
    plt.ioff()
    plt.show()

def create_comparison_plot(original_corners, rotated_corners, angle):
    """Create comparison plot between original and rotated rectangle"""
    plt.figure(figsize=(12, 6))
    
    plt.subplot(1, 2, 1)
    draw_rectangle(original_corners, 0, show_details=False)
    plt.title('Original Rectangle', fontsize=12)
    
    plt.subplot(1, 2, 2)
    draw_rectangle(rotated_corners, angle, show_details=False)
    plt.title(f'Rotated Rectangle {angle:.1f}°', fontsize=12)
    
    plt.tight_layout()
    plt.show()

def set_dark_theme():
    """Apply dark color theme to plots"""
    plt.style.use('dark_background')
    
def reset_theme():
    """Reset to default color theme"""
    plt.style.use('default')