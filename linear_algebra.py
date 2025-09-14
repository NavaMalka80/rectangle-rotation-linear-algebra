"""
linear_algebra.py
================
מודול הפונקציות המתמטיות לאלגברה לינארית

כולל:
- יצירת מטריצות סיבוב
- טרנספורמציות וקטורים
- סיבוב גיאומטריות מורכבות
"""

import numpy as np
import math

def create_rotation_matrix(angle_degrees):
    """
    יוצר מטריצת סיבוב דו-ממדית מזווית במעלות
    
    מטריצת הסיבוב:
    | cos(θ)  -sin(θ) |
    | sin(θ)   cos(θ) |
    
    Args:
        angle_degrees (float): זווית הסיבוב במעלות
    
    Returns:
        np.ndarray: מטריצת סיבוב 2x2
    """
    # המרת מעלות לראדיאנים בצורה ידנית
    radians = angle_degrees * math.pi / 180
    
    # חישוב cos ו-sin
    cos_theta = np.cos(radians)
    sin_theta = np.sin(radians)
    
    # בניית המטריצה ידנית (לא שימוש בפונקציות מוכנות)
    rotation_matrix = np.array([
        [cos_theta, -sin_theta],
        [sin_theta, cos_theta]
    ])
    
    return rotation_matrix

def rotate_vector(vector, rotation_matrix):
    """
    מבצע סיבוב של וקטור 2D באמצעות מטריצת סיבוב
    
    הנוסחה: וקטור_חדש = מטריצת_סיבוב × וקטור_מקורי
    
    Args:
        vector (np.ndarray): וקטור 2D [x, y]
        rotation_matrix (np.ndarray): מטריצת סיבוב 2x2
    
    Returns:
        np.ndarray: וקטור מסובב [x_new, y_new]
    """
    # כפל מטריצה-וקטור באמצעות np.dot
    rotated_vector = np.dot(rotation_matrix, vector)
    return rotated_vector

def rotate_rectangle(corners, angle_degrees):
    """
    מסובב את כל 4 פינות המלבן באותה זווית
    
    Args:
        corners (list): רשימה של 4 וקטורים (פינות המלבן)
        angle_degrees (float): זווית הסיבוב במעלות
    
    Returns:
        list: רשימה של 4 וקטורים מסובבים
    """
    # יצירת מטריצת הסיבוב
    rotation_matrix = create_rotation_matrix(angle_degrees)
    
    # החלת הסיבוב על כל פינה
    rotated_corners = []
    for corner in corners:
        rotated_corner = rotate_vector(corner, rotation_matrix)
        rotated_corners.append(rotated_corner)
    
    return rotated_corners

def degrees_to_radians(degrees):
    """
    המרת מעלות לראדיאנים בצורה ידנית
    
    Args:
        degrees (float): זווית במעלות
    
    Returns:
        float: זווית בראדיאנים
    """
    return degrees * math.pi / 180

def radians_to_degrees(radians):
    """
    המרת ראדיאנים למעלות בצורה ידנית
    
    Args:
        radians (float): זווית בראדיאנים
    
    Returns:
        float: זווית במעלות
    """
    return radians * 180 / math.pi

def get_rotation_matrix_info(angle_degrees):
    """
    מחזיר מידע מפורט על מטריצת סיבוב
    
    Args:
        angle_degrees (float): זווית הסיבוב במעלות
    
    Returns:
        dict: מידע על המטריצה
    """
    matrix = create_rotation_matrix(angle_degrees)
    radians = degrees_to_radians(angle_degrees)
    
    return {
        'matrix': matrix,
        'angle_degrees': angle_degrees,
        'angle_radians': radians,
        'cos_value': matrix[0, 0],
        'sin_value': matrix[1, 0],
        'determinant': np.linalg.det(matrix),
        'is_orthogonal': np.allclose(np.dot(matrix, matrix.T), np.eye(2))
    }

def rotate_multiple_shapes(shapes_list, angle_degrees):
    """
    מסובב מספר צורות בו-זמנית
    
    Args:
        shapes_list (list): רשימה של צורות (כל צורה היא רשימה של נקודות)
        angle_degrees (float): זווית הסיבוב במעלות
    
    Returns:
        list: רשימה של צורות מסובבות
    """
    rotated_shapes = []
    for shape in shapes_list:
        rotated_shape = rotate_rectangle(shape, angle_degrees)
        rotated_shapes.append(rotated_shape)
    
    return rotated_shapes

# פונקציות עזר נוספות
def calculate_distance_from_origin(vector):
    """
    מחשב מרחק וקטור מהראשית
    
    Args:
        vector (np.ndarray): וקטור 2D
    
    Returns:
        float: המרחק מהראשית
    """
    return np.sqrt(vector[0]**2 + vector[1]**2)

def get_rectangle_center(corners):
    """
    מחשב את מרכז המלבן
    
    Args:
        corners (list): רשימה של 4 פינות המלבן
    
    Returns:
        np.ndarray: נקודת המרכז [x, y]
    """
    x_coords = [corner[0] for corner in corners]
    y_coords = [corner[1] for corner in corners]
    
    center_x = sum(x_coords) / len(x_coords)
    center_y = sum(y_coords) / len(y_coords)
    
    return np.array([center_x, center_y])

def validate_rotation_matrix(matrix):
    """
    בודק אם המטריצה היא מטריצת סיבוב תקינה
    
    Args:
        matrix (np.ndarray): מטריצה לבדיקה
    
    Returns:
        bool: True אם המטריצה תקינה
    """
    # בדיקה שהמטריצה היא 2x2
    if matrix.shape != (2, 2):
        return False
    
    # בדיקה שהדטרמיננטה היא 1 (בקירוב)
    det = np.linalg.det(matrix)
    if not np.isclose(det, 1.0):
        return False
    
    # בדיקה שהמטריצה היא אורתוגונלית
    is_orthogonal = np.allclose(np.dot(matrix, matrix.T), np.eye(2))
    
    return is_orthogonal