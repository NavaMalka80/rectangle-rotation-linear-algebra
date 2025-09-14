import sys
import math
from linear_algebra import (
    create_rotation_matrix, 
    rotate_rectangle, 
    get_rotation_matrix_info,
    validate_rotation_matrix
)
from visualization import (
    setup_plot, 
    draw_rectangle, 
    create_animation_frame,
    draw_rotation_trail,
    display_matrix_info,
    close_animation
)
from rectangle_data import (
    INITIAL_RECTANGLE_CORNERS,
    ROTATION_SETTINGS,
    MESSAGES,
    PROGRAM_INFO,
    SPECIAL_ANGLES,
    TOTAL_FRAMES,
    validate_settings
)

def display_program_info():
    """מציג מידע על התוכנית"""
    print(MESSAGES['welcome'])
    for feature in PROGRAM_INFO['features']:
        print(f"• {feature}")
    print("=" * 60)

def demo_rotation_matrix():
    """פונקציה להדגמת עקרונות מטריצת הסיבוב"""
    print(MESSAGES['matrix_demo'])
    
    # דוגמאות למטריצות סיבוב של זוויות מיוחדות
    for angle_name, angle_value in SPECIAL_ANGLES.items():
        if angle_value <= 180:  # הצג רק כמה דוגמאות
            matrix_info = get_rotation_matrix_info(angle_value)
            matrix = matrix_info['matrix']
            
            print(f"\nמטריצת סיבוב עבור {angle_value}° ({angle_name}):")
            print(f"| {matrix[0,0]:8.3f}  {matrix[0,1]:8.3f} |")
            print(f"| {matrix[1,0]:8.3f}  {matrix[1,1]:8.3f} |")
            print(f"דטרמיננטה: {matrix_info['determinant']:.3f}")
            print(f"אורתוגונלית: {matrix_info['is_orthogonal']}")
    
    # דוגמה לסיבוב נקודה
    print(f"\nדוגמה: סיבוב הנקודה (1, 0) ב-90 מעלות:")
    import numpy as np
    from linear_algebra import rotate_vector
    
    point = np.array([1, 0])
    matrix = create_rotation_matrix(90)
    rotated_point = rotate_vector(point, matrix)
    
    print(f"נקודה מקורית: ({point[0]}, {point[1]})")
    print(f"נקודה מסובבת: ({rotated_point[0]:.3f}, {rotated_point[1]:.3f})")

def animate_rotation():
    """הפונקציה הראשית שמריצה את האנימציה"""
    
    # בדיקת תקינות ההגדרות
    if not validate_settings():
        print("❌ שגיאה: ההגדרות לא תקינות!")
        return
    
    # הכנת הגרף
    setup_plot()
    
    # משתנים לאנימציה
    angle = ROTATION_SETTINGS['start_angle']
    step = ROTATION_SETTINGS['step_size']
    frame_count = 0
    trail_points = []  # לשמירת עקבות הסיבוב
    
    print(MESSAGES['animation_running'])
    
    try:
        while True:
            # סיבוב המלבן לזווית הנוכחית
            rotated_corners = rotate_rectangle(INITIAL_RECTANGLE_CORNERS, angle)
            
            # הוספה לעקבות אם מופעל
            if ROTATION_SETTINGS['show_trail']:
                trail_points.append(rotated_corners)
                # שמירה על אורך עקבות מוגבל
                if len(trail_points) > ROTATION_SETTINGS['trail_length']:
                    trail_points.pop(0)
            
            # יצירת הפריים
            create_animation_frame(rotated_corners, angle, frame_count + 1, TOTAL_FRAMES)
            
            # הוספת עקבות אם מופעל
            if ROTATION_SETTINGS['show_trail'] and len(trail_points) > 1:
                draw_rotation_trail(trail_points, current_corner_index=0)
            
            # הצגת מידע מטריצה (אופציונלי)
            if frame_count % 18 == 0:  # כל 90 מעלות
                matrix = create_rotation_matrix(angle)
                display_matrix_info(matrix, angle)
            
            # הצגת מידע בקונסול
            radians = angle * math.pi / 180
            print(f"זווית: {angle:6.1f}° | ראדיאנים: {radians:6.3f} | "
                  f"פריים: {frame_count + 1}/{TOTAL_FRAMES}")
            
            # עדכון משתנים
            angle += step
            frame_count += 1
            
            # בדיקה לסיבוב מלא
            if angle >= ROTATION_SETTINGS['end_angle']:
                if ROTATION_SETTINGS['continuous_rotation']:
                    angle = ROTATION_SETTINGS['start_angle']
                    frame_count = 0
                    trail_points = []  # איפוס עקבות
                    print(MESSAGES['full_rotation'])
                else:
                    break
    
    except KeyboardInterrupt:
        print(MESSAGES['animation_stopped'])
    
    except Exception as e:
        print(f"❌ שגיאה באנימציה: {e}")
        print("האנימציה הופסקה בגלל שגיאה טכנית")
    
    finally:
        close_animation()

def interactive_mode():
    """מצב אינטראקטיבי למשתמש"""
    while True:
        print("\n" + "="*50)
        print("🔄 תפריט אינטראקטיבי")
        print("="*50)
        print("1. הצג מידע על התוכנית")
        print("2. הדגמת מטריצות סיבוב")
        print("3. הרץ אנימציה רגילה")
        print("4. הרץ אנימציה עם עקבות")
        print("5. בדוק הגדרות")
        print("6. יציאה")
        print("-"*50)
        
        try:
            choice = input("בחר אפשרות (1-6): ").strip()
            
            if choice == '1':
                display_program_info()
                
            elif choice == '2':
                demo_rotation_matrix()
                
            elif choice == '3':
                ROTATION_SETTINGS['show_trail'] = False
                animate_rotation()
                
            elif choice == '4':
                ROTATION_SETTINGS['show_trail'] = True
                print("🎯 מצב עקבות מופעל - תוכל לראות את הנתיב של הפינות")
                animate_rotation()
                ROTATION_SETTINGS['show_trail'] = False  # איפוס
                
            elif choice == '5':
                check_system_status()
                
            elif choice == '6':
                print("👋 תודה שהשתמשת באפליקציה!")
                sys.exit(0)
                
            else:
                print("❌ בחירה לא תקינה, נסה שנית")
                
        except KeyboardInterrupt:
            print("\n👋 יציאה...")
            sys.exit(0)
        except Exception as e:
            print(f"❌ שגיאה: {e}")

def check_system_status():
    """בודק את סטטוס המערכת וההגדרות"""
    print("\n🔍 בדיקת סטטוס המערכת:")
    print("-" * 30)
    
    # בדיקת ההגדרות
    settings_ok = validate_settings()
    print(f"✅ הגדרות תקינות: {'כן' if settings_ok else 'לא'}")
    
    # בדיקת מודולים
    try:
        import numpy as np
        import matplotlib.pyplot as plt
        print("✅ מודולים נטענו בהצלחה")
    except ImportError as e:
        print(f"❌ שגיאה בטעינת מודולים: {e}")
        return
    
    # בדיקת נתונים
    corners_count = len(INITIAL_RECTANGLE_CORNERS)
    print(f"✅ מספר פינות: {corners_count}")
    
    # בדיקת מטריצת סיבוב לדוגמה
    try:
        test_matrix = create_rotation_matrix(45)
        matrix_valid = validate_rotation_matrix(test_matrix)
        print(f"✅ מטריצת סיבוב תקינה: {'כן' if matrix_valid else 'לא'}")
    except Exception as e:
        print(f"❌ שגיאה במטריצת סיבוב: {e}")
    
    # מידע על הגדרות נוכחיות
    print(f"\n📊 הגדרות נוכחיות:")
    print(f"   • קפיצת זווית: {ROTATION_SETTINGS['step_size']}°")
    print(f"   • מהירות אנימציה: {ROTATION_SETTINGS['animation_speed']}s")
    print(f"   • סיבוב רציף: {'כן' if ROTATION_SETTINGS['continuous_rotation'] else 'לא'}")

def quick_demo():
    """הדגמה מהירה ללא אינטראקציה"""
    print("🚀 הדגמה מהירה של סיבוב מלבן")
    print("האנימציה תרוץ לסיבוב אחד מלא...")
    
    # הגדרות להדגמה מהירה
    original_continuous = ROTATION_SETTINGS['continuous_rotation']
    original_step = ROTATION_SETTINGS['step_size']
    
    ROTATION_SETTINGS['continuous_rotation'] = False
    ROTATION_SETTINGS['step_size'] = 10  # קפיצות גדולות יותר
    
    try:
        animate_rotation()
    finally:
        # החזרת ההגדרות המקוריות
        ROTATION_SETTINGS['continuous_rotation'] = original_continuous
        ROTATION_SETTINGS['step_size'] = original_step

def main():
    """הפונקציה הראשית של התוכנית"""
    try:
        # בדיקה אם יש ארגומנטים בשורת הפקודה
        if len(sys.argv) > 1:
            arg = sys.argv[1].lower()
            
            if arg in ['--quick', '-q']:
                quick_demo()
            elif arg in ['--demo', '-d']:
                demo_rotation_matrix()
            elif arg in ['--help', '-h']:
                display_program_info()
                print("\nאפשרויות שורת פקודה:")
                print("  --quick, -q    הדגמה מהירה")
                print("  --demo, -d     הדגמת מטריצות")
                print("  --help, -h     עזרה")
                print("  --interactive, -i  מצב אינטראקטיבי")
            elif arg in ['--interactive', '-i']:
                interactive_mode()
            else:
                print(f"❌ ארגומנט לא מוכר: {arg}")
                print("השתמש ב --help לעזרה")
        else:
            # הפעלה רגילה
            display_program_info()
            demo_rotation_matrix()
            input(MESSAGES['start_animation'])
            animate_rotation()
            
    except KeyboardInterrupt:
        print(MESSAGES['animation_stopped'])
    except Exception as e:
        print(f"❌ שגיאה כללית: {e}")
        print("תוכנית מסתיימת...")

if __name__ == "__main__":
    main()