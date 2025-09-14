"""
rectangle_data.py
================
Data definitions and configuration settings for the rectangle rotation program.
Contains initial coordinates, display settings, colors, and animation parameters.
"""

import numpy as np

# Rectangle definition - centered at origin
INITIAL_RECTANGLE_CORNERS = [
    np.array([-2.0, -1.0]),  # Bottom-left
    np.array([2.0, -1.0]),   # Bottom-right
    np.array([2.0, 1.0]),    # Top-right
    np.array([-2.0, 1.0])    # Top-left
]

RECTANGLE_WIDTH = 4.0
RECTANGLE_HEIGHT = 2.0
RECTANGLE_CENTER = np.array([0.0, 0.0])

# Animation settings
ROTATION_SETTINGS = {
    'start_angle': 0,
    'end_angle': 360,
    'step_size': 5,
    'animation_speed': 0.1,
    'continuous_rotation': True,
    'show_trail': False,
    'trail_length': 20
}

TOTAL_FRAMES = int((ROTATION_SETTINGS['end_angle'] - ROTATION_SETTINGS['start_angle']) 
                   / ROTATION_SETTINGS['step_size'])

# Color scheme
COLORS = {
    'corner_color': 'red',
    'line_color': 'gray',
    'center_color': 'blue',
    'axis_color': 'black',
    'grid_color': 'lightgray',
    'text_color': 'darkblue',
    'trail_color': 'orange',
    'vector_color': 'green',
    'highlight_color': 'yellow'
}

COLOR_THEMES = {
    'classic': COLORS,
    
    'dark': {
        'corner_color': 'cyan',
        'line_color': 'white',
        'center_color': 'yellow',
        'axis_color': 'white',
        'grid_color': 'gray',
        'text_color': 'white',
        'trail_color': 'magenta',
        'vector_color': 'lime',
        'highlight_color': 'orange'
    },
    
    'colorful': {
        'corner_color': 'purple',
        'line_color': 'navy',
        'center_color': 'gold',
        'axis_color': 'black',
        'grid_color': 'lightblue',
        'text_color': 'darkred',
        'trail_color': 'crimson',
        'vector_color': 'forestgreen',
        'highlight_color': 'hotpink'
    }
}

# Display settings
PLOT_SETTINGS = {
    'figure_size': (10, 8),
    'x_limits': (-4, 4),
    'y_limits': (-4, 4),
    'aspect_ratio': 'equal',
    'title_font_size': 14,
    'label_font_size': 12,
    'legend_font_size': 10,
    'line_width': 2,
    'corner_size': 80,
    'grid_alpha': 0.3,
    'animation_delay': 0.1
}

# Program information
PROGRAM_INFO = {
    'title': 'Rectangle Rotation - Linear Algebra Demonstration',
    'version': '2.0.0',
    'author': 'Claude AI Assistant',
    'description': 'Program demonstrating linear algebra principles through rectangle rotation',
    'features': [
        'Manual rotation matrix creation',
        'Matrix-vector multiplication',
        'Linear transformations',
        '2D rotation visualization',
        'Modular code structure'
    ]
}

# User messages
MESSAGES = {
    'welcome': f"""
{PROGRAM_INFO['title']}
{'=' * 60}
The program demonstrates:""",
    
    'start_animation': "\nPress Enter to start animation...",
    
    'animation_running': """
Starting rectangle rotation animation...
Press Ctrl+C to stop
{'-' * 40}""",
    
    'animation_stopped': """
{'=' * 50}
Animation stopped by user
Thank you for using the rectangle rotation application!
{'=' * 50}""",
    
    'full_rotation': """
{'-' * 40}
Full rotation completed, restarting...
{'-' * 40}""",
    
    'matrix_demo': """
{'='*60}
Rotation Matrix Principles Demonstration
{'='*60}"""
}

# Special angles for demonstration
SPECIAL_ANGLES = {
    'right_angle': 90,
    'straight_angle': 180,
    'full_rotation': 360,
    'half_right': 45,
    'third_right': 30,
    'sixth_right': 60
}

# Test vectors
TEST_VECTORS = [
    np.array([1, 0]),
    np.array([0, 1]),
    np.array([1, 1]),
    np.array([-1, 1])
]

# Default settings backup
DEFAULT_SETTINGS = {
    'corners': INITIAL_RECTANGLE_CORNERS,
    'colors': COLORS,
    'plot_settings': PLOT_SETTINGS,
    'rotation_step': 5,
    'animation_delay': 0.1
}

def get_current_theme():
    """Return current color theme"""
    return COLORS

def set_color_theme(theme_name):
    """Set new color theme"""
    global COLORS
    if theme_name in COLOR_THEMES:
        COLORS.update(COLOR_THEMES[theme_name])
        return True
    return False

def get_rectangle_info():
    """Return detailed rectangle information"""
    return {
        'corners': INITIAL_RECTANGLE_CORNERS,
        'width': RECTANGLE_WIDTH,
        'height': RECTANGLE_HEIGHT,
        'center': RECTANGLE_CENTER,
        'area': RECTANGLE_WIDTH * RECTANGLE_HEIGHT,
        'perimeter': 2 * (RECTANGLE_WIDTH + RECTANGLE_HEIGHT)
    }

def validate_settings():
    """Check if all settings are valid"""
    try:
        if len(INITIAL_RECTANGLE_CORNERS) != 4:
            return False
            
        if ROTATION_SETTINGS['step_size'] <= 0:
            return False
            
        required_colors = ['corner_color', 'line_color', 'center_color']
        if not all(color in COLORS for color in required_colors):
            return False
            
        return True
    except:
        return False