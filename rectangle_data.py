"""
rectangle_data.py
================
מודול הנתונים וההגדרות של התוכנית

כולל:
- הגדרות צבעים ועיצוב
- נתוני המלבן הבסיסי
- פרמטרים של האנימציה
- הגדרות תצוגה
"""

import numpy as np

# ==================== הגדרות המלבן ====================

# פינות המלבן המקורי (מרכז בראשית הצירים)
INITIAL_RECTANGLE_CORNERS = [
    np.array([-2.0, -1.0]),  # פינה 1: שמאל-תחתון
    np.array([2.0, -1.0]),   # פינה 2: ימין-תחתון
    np.array([2.0, 1.0]),    # פינה 3: ימין-עליון
    np.array([-2.0, 1.0])    # פינה 4: שמאל-עליון
]

# מידות המלבן
RECTANGLE_WIDTH = 4.0
RECTANGLE_HEIGHT = 2.0
RECTANGLE_CENTER = np.array([0.0, 0.0])

# ==================== הגדרות אנימציה ====================

# פרמטרי סיבוב
ROTATION_SETTINGS = {
    'start_angle': 0,           # זווית התחלה (מעלות)
    'end_angle': 360,           # זווית סיום (מעלות)
    'step_size': 5,             # גודל הקפיצה (מעלות)
    'animation_speed': 0.1,     # השהיה בין פריימים (שניות)
    'continuous_rotation': True, # האם לחזור על הסיבוב
    'show_trail': False,        # האם להציג עקבות
    'trail_length': 20          # אורך העקבות המקסימלי
}

# חישוב מספר הפריימים
TOTAL_FRAMES = int((ROTATION_SETTINGS['end_angle'] - ROTATION_SETTINGS['start_angle']) 
                   / ROTATION_SETTINGS['step_size'])

# ==================== הגדרות צבעים ====================

COLORS = {
    # צבעי המלבן
    'corner_color': 'red',          # צבע פינות המלבן
    'line_color': 'gray',           # צבע קווי המלבן
    'center_color': 'blue',         # צבע נקודת המרכז
    
    # צבעי מערכת הצירים
    'axis_color': 'black',          # צבע צירי הקואורדינטות
    'grid_color': 'lightgray',      # צבע הרשת
    
    # צבעים נוספים
    'text_color': 'darkblue',       # צבע טקסט
    'trail_color': 'orange',        # צבע עקבות הסיבוב
    'vector_color': 'green',        # צבע וקטורים
    'highlight_color': 'yellow'     # צבע הדגשה
}

# ערכות צבעים חלופיות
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

# ==================== הגדרות תצוגה ====================

PLOT_SETTINGS = {
    # גודל ומבנה הגרף
    'figure_size': (10, 8),         # גודל החלון
    'x_limits': (-4, 4),            # גבולות ציר X
    'y_limits': (-4, 4),            # גבולות ציר Y
    'aspect_ratio': 'equal',        # יחס גובה-רוחב
    
    # גדלים וגופנים
    'title_font_size': 14,          # גודל כותרת
    'label_font_size': 12,          # גודל תוויות צירים
    'legend_font_size': 10,         # גודל מקרא
    
    # עיצוב אלמנטים
    'line_width': 2,                # עובי קווים
    'corner_size': 80,              # גודל נקודות פינות
    'grid_alpha': 0.3,              # שקיפות הרשת
    'animation_delay': 0.1          # השהיה באנימציה
}

# ==================== הגדרות מידע ====================

# מידע על התוכנית
PROGRAM_INFO = {
    'title': '🔄 אפליקציית סיבוב מלבן באמצעות אלגברה לינארית 🔄',
    'version': '2.0.0',
    'author': 'Claude AI Assistant',
    'description': 'תוכנית המדגימה עקרונות אלגברה לינארית דרך סיבוב מלבן',
    'features': [
        'יצירת מטריצות סיבוב ידנית',
        'כפל מטריצה-וקטור',
        'טרנספורמציות לינאריות',
        'ויזואליזציה של סיבובים במרחב 2D',
        'מבנה מודולרי ומסודר'
    ]
}

# הודעות למשתמש
MESSAGES = {
    'welcome': f"""
{PROGRAM_INFO['title']}
{'=' * 60}
התוכנית מדגימה:""",
    
    'start_animation': "\nלחץ Enter להתחלת האנימציה...",
    
    'animation_running': """
מתחיל אנימציית סיבוב המלבן...
לעצירה, לחץ Ctrl+C
{'-' * 40}""",
    
    'animation_stopped': """
{'=' * 50}
האנימציה הופסקה על ידי המשתמש
תודה שהשתמשת באפליקציית סיבוב המלבן!
{'=' * 50}""",
    
    'full_rotation': """
{'-' * 40}
סיבוב מלא הושלם, מתחיל מחדש...
{'-' * 40}""",
    
    'matrix_demo': """
{'='*60}
הדגמת עקרונות מטריצת סיבוב
{'='*60}"""
}

# ==================== נתוני דוגמה ====================

# דוגמאות לזוויות מיוחדות
SPECIAL_ANGLES = {
    'right_angle': 90,      # זווית ישרה
    'straight_angle': 180,  # זווית פשוטה
    'full_rotation': 360,   # סיבוב מלא
    'half_right': 45,       # חצי זווית ישרה
    'third_right': 30,      # שליש זווית ישרה
    'sixth_right': 60       # שני שליש זווית ישרה
}

# נקודות בדיקה למטריצות
TEST_VECTORS = [
    np.array([1, 0]),       # וקטור יחידה בכיוון X
    np.array([0, 1]),       # וקטור יחידה בכיוון Y
    np.array([1, 1]),       # וקטור אלכסוני
    np.array([-1, 1])       # וקטור אלכסוני הפוך
]

# ==================== הגדרות גיבוי ====================

# הגדרות ברירת מחדל במקרה של שגיאה
DEFAULT_SETTINGS = {
    'corners': INITIAL_RECTANGLE_CORNERS,
    'colors': COLORS,
    'plot_settings': PLOT_SETTINGS,
    'rotation_step': 5,
    'animation_delay': 0.1
}

# ==================== פונקציות עזר ====================

def get_current_theme():
    """מחזיר את ערכת הצבעים הנוכחית"""
    return COLORS

def set_color_theme(theme_name):
    """מגדיר ערכת צבעים חדשה"""
    global COLORS
    if theme_name in COLOR_THEMES:
        COLORS.update(COLOR_THEMES[theme_name])
        return True
    return False

def get_rectangle_info():
    """מחזיר מידע מפורט על המלבן"""
    return {
        'corners': INITIAL_RECTANGLE_CORNERS,
        'width': RECTANGLE_WIDTH,
        'height': RECTANGLE_HEIGHT,
        'center': RECTANGLE_CENTER,
        'area': RECTANGLE_WIDTH * RECTANGLE_HEIGHT,
        'perimeter': 2 * (RECTANGLE_WIDTH + RECTANGLE_HEIGHT)
    }

def validate_settings():
    """בודק שכל ההגדרות תקינות"""
    try:
        # בדיקת פינות המלבן
        if len(INITIAL_RECTANGLE_CORNERS) != 4:
            return False
        
        # בדיקת הגדרות סיבוב
        if ROTATION_SETTINGS['step_size'] <= 0:
            return False
            
        # בדיקת צבעים
        required_colors = ['corner_color', 'line_color', 'center_color']
        if not all(color in COLORS for color in required_colors):
            return False
            
        return True
    except:
        return False