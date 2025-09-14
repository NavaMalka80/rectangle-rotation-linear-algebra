"""
visualization.py
===============
מודול פונקציות הציור והתצוגה החזותית

כולל:
- ציור מלבנים וצורות גיאומטריות
- אנימציות וסיבובים חזותיים
- עיצוב גרפים ותרשימים
"""

import matplotlib.pyplot as plt
import numpy as np
from rectangle_data import COLORS, PLOT_SETTINGS

def setup_plot():
    """
    מגדיר את הגרף הבסיסי עם כל ההגדרות הנדרשות
    """
    plt.figure(figsize=PLOT_SETTINGS['figure_size'])
    plt.ion()  # הפעלת מצב אינטראקטיבי

def draw_rectangle(corners, angle, show_details=True):
    """
    מציור את המלבן עם הפינות והקווים
    
    Args:
        corners (list): 4 פינות המלבן המסובב
        angle (float): הזווית הנוכחית (להצגה בכותרת)
        show_details (bool): האם להציג פרטים נוספים
    """
    # נקה את הגרף
    plt.clf()
    
    # הגדרות הגרף
    plt.xlim(PLOT_SETTINGS['x_limits'])
    plt.ylim(PLOT_SETTINGS['y_limits'])
    plt.grid(True, alpha=0.3)
    plt.axis('equal')
    
    # כותרת דינמית
    title = f'סיבוב מלבן - זווית: {angle:.1f}°'
    if show_details:
        title += f' | ראדיאנים: {angle * np.pi / 180:.3f}'
    
    plt.title(title, fontsize=PLOT_SETTINGS['title_font_size'], pad=20)
    plt.xlabel('X', fontsize=PLOT_SETTINGS['label_font_size'])
    plt.ylabel('Y', fontsize=PLOT_SETTINGS['label_font_size'])
    
    # המרת הפינות למערכים נפרדים של x ו-y
    x_coords = [corner[0] for corner in corners]
    y_coords = [corner[1] for corner in corners]
    
    # הוספת הנקודה הראשונה בסוף כדי לסגור את הפוליגון
    x_coords.append(x_coords[0])
    y_coords.append(y_coords[0])
    
    # ציור הקווים המחברים (אפור)
    plt.plot(x_coords, y_coords, 
             color=COLORS['line_color'], 
             linewidth=PLOT_SETTINGS['line_width'], 
             label='קווי המלבן')
    
    # ציור נקודות הפינות (אדום)
    plt.scatter(x_coords[:-1], y_coords[:-1], 
                color=COLORS['corner_color'], 
                s=PLOT_SETTINGS['corner_size'], 
                zorder=5, 
                label='פינות המלבן')
    
    # הוספת מספרי פינות אם נדרש
    if show_details:
        for i, (x, y) in enumerate(zip(x_coords[:-1], y_coords[:-1])):
            plt.annotate(f'{i+1}', (x, y), xytext=(5, 5), textcoords='offset points',
                        fontsize=10, fontweight='bold', color=COLORS['text_color'])
    
    # ציון הרשת והמרכז
    plt.axhline(y=0, color=COLORS['axis_color'], linewidth=0.5)
    plt.axvline(x=0, color=COLORS['axis_color'], linewidth=0.5)
    plt.scatter([0], [0], color=COLORS['center_color'], 
                s=50, marker='+', label='מרכז', linewidth=3)
    
    if show_details:
        plt.legend()

def draw_coordinate_system():
    """
    מציור מערכת צירים מפורטת
    """
    # ציור צירים מורחבים
    plt.axhline(y=0, color='black', linewidth=1, alpha=0.8)
    plt.axvline(x=0, color='black', linewidth=1, alpha=0.8)
    
    # סימון נקודות על הצירים
    for i in range(-4, 5):
        if i != 0:
            plt.plot(i, 0, 'ko', markersize=3)
            plt.plot(0, i, 'ko', markersize=3)
            plt.text(i, -0.2, str(i), ha='center', fontsize=8)
            plt.text(-0.2, i, str(i), va='center', fontsize=8)

def create_animation_frame(corners, angle, frame_number, total_frames):
    """
    יוצר פריים יחיד באנימציה
    
    Args:
        corners (list): פינות המלבן
        angle (float): זווית נוכחית
        frame_number (int): מספר הפריים הנוכחי
        total_frames (int): סך כל הפריימים
    """
    draw_rectangle(corners, angle, show_details=True)
    
    # הוספת מידע על התקדמות האנימציה
    progress = (frame_number / total_frames) * 100
    status_text = f'פריים: {frame_number}/{total_frames} | התקדמות: {progress:.1f}%'
    plt.figtext(0.02, 0.02, status_text, fontsize=8, 
                bbox=dict(boxstyle="round,pad=0.3", facecolor="lightgray"))
    
    plt.draw()
    plt.pause(PLOT_SETTINGS['animation_delay'])

def draw_rotation_trail(trail_points, current_corner_index=0):
    """
    מציור עקבות הסיבוב של פינה מסוימת
    
    Args:
        trail_points (list): רשימה של נקודות העקבות
        current_corner_index (int): אינדקס הפינה לעקיבה
    """
    if len(trail_points) > 1:
        x_trail = [point[current_corner_index][0] for point in trail_points]
        y_trail = [point[current_corner_index][1] for point in trail_points]
        
        plt.plot(x_trail, y_trail, 
                color=COLORS['trail_color'], 
                linewidth=1, 
                alpha=0.6, 
                linestyle='--', 
                label=f'עקבות פינה {current_corner_index + 1}')

def show_rotation_vectors(corners, center_point=None):
    """
    מציג וקטורים מהמרכז לכל פינה
    
    Args:
        corners (list): פינות המלבן
        center_point (np.ndarray): נקודת המרכז (אופציונלי)
    """
    if center_point is None:
        center_point = np.array([0, 0])
    
    for i, corner in enumerate(corners):
        # וקטור מהמרכז לפינה
        dx = corner[0] - center_point[0]
        dy = corner[1] - center_point[1]
        
        plt.arrow(center_point[0], center_point[1], dx, dy,
                 head_width=0.1, head_length=0.1,
                 fc=COLORS['vector_color'], ec=COLORS['vector_color'],
                 alpha=0.5, length_includes_head=True)

def display_matrix_info(rotation_matrix, angle):
    """
    מציג מידע על מטריצת הסיבוב על הגרף
    
    Args:
        rotation_matrix (np.ndarray): מטריצת הסיבוב
        angle (float): זווית הסיבוב
    """
    matrix_text = f'מטריצת סיבוב ({angle:.1f}°):\n'
    matrix_text += f'[{rotation_matrix[0,0]:6.3f}  {rotation_matrix[0,1]:6.3f}]\n'
    matrix_text += f'[{rotation_matrix[1,0]:6.3f}  {rotation_matrix[1,1]:6.3f}]'
    
    plt.figtext(0.78, 0.85, matrix_text, fontsize=9, 
                bbox=dict(boxstyle="round,pad=0.5", 
                         facecolor="lightyellow",
                         edgecolor="gray"))

def save_frame(filename, dpi=100):
    """
    שמירת הפריים הנוכחי כקובץ תמונה
    
    Args:
        filename (str): שם הקובץ
        dpi (int): רזולוציה
    """
    plt.savefig(filename, dpi=dpi, bbox_inches='tight')
    print(f"נשמר פריים: {filename}")

def close_animation():
    """
    סוגר את האנימציה בצורה נאה
    """
    plt.ioff()  # כיבוי מצב אינטראקטיבי
    plt.show()

def create_comparison_plot(original_corners, rotated_corners, angle):
    """
    יוצר גרף השוואה בין המלבן המקורי למסובב
    
    Args:
        original_corners (list): פינות המלבן המקורי
        rotated_corners (list): פינות המלבן המסובב
        angle (float): זווית הסיבוב
    """
    plt.figure(figsize=(12, 6))
    
    # גרף משמאל - מלבן מקורי
    plt.subplot(1, 2, 1)
    draw_rectangle(original_corners, 0, show_details=False)
    plt.title('מלבן מקורי', fontsize=12)
    
    # גרף מימין - מלבן מסובב
    plt.subplot(1, 2, 2)
    draw_rectangle(rotated_corners, angle, show_details=False)
    plt.title(f'מלבן מסובב ב-{angle:.1f}°', fontsize=12)
    
    plt.tight_layout()
    plt.show()

# פונקציות עזר לעיצוב
def set_dark_theme():
    """
    מגדיר ערכת צבעים כהה לגרפים
    """
    plt.style.use('dark_background')
    
def reset_theme():
    """
    מחזיר לערכת הצבעים הברירת מחדל
    """
    plt.style.use('default')