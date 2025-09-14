"""
linear_algebra.py
================
Mathematical functions for linear algebra operations.
Contains rotation matrices, vector transformations, and geometric operations.

This module implements the core mathematical principles of 2D linear transformations:
- Rotation matrices: R(θ) = [[cos(θ), -sin(θ)], [sin(θ), cos(θ)]]
- Vector transformations: v' = R(θ) * v
- Geometric rotations around the origin

מודול הפונקציות המתמטיות לאלגברה לינארית - מכיל מטריצות סיבוב וטרנספורמציות וקטורים
"""

import numpy as np
import math

def create_rotation_matrix(angle_degrees):
    """
    Create 2D rotation matrix from angle in degrees.
    
    Mathematical Foundation:
    A 2D rotation matrix has the form:
    R(θ) = | cos(θ)  -sin(θ) |
           | sin(θ)   cos(θ) |
    
    This matrix rotates vectors counterclockwise by angle θ while preserving:
    - Vector lengths (isometric transformation)
    - Angles between vectors
    - Handedness/orientation
    
    Properties:
    - det(R) = 1 (preserves area)
    - R^T = R^(-1) (orthogonal matrix)
    - ||R*v|| = ||v|| (length preservation)
    
    Args:
        angle_degrees (float): Rotation angle in degrees
        
    Returns:
        np.ndarray: 2x2 rotation matrix
        
    יוצר מטריצת סיבוב דו-ממדית מזווית במעלות
    """
    radians = angle_degrees * math.pi / 180
    cos_theta = np.cos(radians)
    sin_theta = np.sin(radians)
    
    rotation_matrix = np.array([
        [cos_theta, -sin_theta],
        [sin_theta, cos_theta]
    ])
    
    return rotation_matrix

def rotate_vector(vector, rotation_matrix):
    """
    Apply rotation matrix to a 2D vector using matrix-vector multiplication.
    
    Mathematical Operation:
    v' = R * v
    where:
    - v' is the rotated vector
    - R is the 2x2 rotation matrix
    - v is the original vector
    
    Matrix Multiplication Details:
    |x'|   |cos(θ)  -sin(θ)| |x|   |x*cos(θ) - y*sin(θ)|
    |y'| = |sin(θ)   cos(θ)| |y| = |x*sin(θ) + y*cos(θ)|
    
    Geometric Interpretation:
    - The vector rotates around the origin
    - Distance from origin remains unchanged
    - Angle with respect to x-axis changes by θ
    
    Args:
        vector (np.ndarray): 2D vector [x, y]
        rotation_matrix (np.ndarray): 2x2 rotation matrix
        
    Returns:
        np.ndarray: Rotated vector [x', y']
        
    מבצע סיבוב וקטור באמצעות כפל מטריצה-וקטור
    """
    rotated_vector = np.dot(rotation_matrix, vector)
    return rotated_vector

def rotate_rectangle(corners, angle_degrees):
    """
    Rotate all 4 corners of rectangle by the same angle using linear transformation.
    
    Linear Transformation Principle:
    T(v₁ + v₂) = T(v₁) + T(v₂)  (Additivity)
    T(cv) = cT(v)                (Homogeneity)
    
    For rotation: T(v) = R(θ) * v
    
    Geometric Properties Preserved:
    - Shape of the rectangle (rigid body transformation)
    - Relative distances between corners
    - Angles between edges (90° remains 90°)
    - Area of the rectangle
    
    Mathematical Process:
    1. Create rotation matrix R(θ)
    2. Apply R(θ) to each corner vector
    3. Result: rotated rectangle centered at origin
    
    Args:
        corners (list): List of 4 corner vectors
        angle_degrees (float): Rotation angle in degrees
        
    Returns:
        list: List of 4 rotated corner vectors
        
    מסובב את כל 4 פינות המלבן באותה זווית
    """
    rotation_matrix = create_rotation_matrix(angle_degrees)
    
    rotated_corners = []
    for corner in corners:
        rotated_corner = rotate_vector(corner, rotation_matrix)
        rotated_corners.append(rotated_corner)
    
    return rotated_corners

def degrees_to_radians(degrees):
    """
    Convert degrees to radians using the mathematical relationship.
    
    Mathematical Formula:
    radians = degrees × (π / 180)
    
    This conversion is necessary because:
    - Trigonometric functions (sin, cos) expect radians
    - Degrees are more intuitive for human input
    - π radians = 180 degrees (semicircle)
    
    Args:
        degrees (float): Angle in degrees
        
    Returns:
        float: Angle in radians
        
    המרת מעלות לראדיאנים
    """
    return degrees * math.pi / 180

def radians_to_degrees(radians):
    """
    Convert radians to degrees using the inverse relationship.
    
    Mathematical Formula:
    degrees = radians × (180 / π)
    
    Args:
        radians (float): Angle in radians
        
    Returns:
        float: Angle in degrees
        
    המרת ראדיאנים למעלות
    """
    return radians * 180 / math.pi

def get_rotation_matrix_info(angle_degrees):
    """
    Get comprehensive information about rotation matrix properties.
    
    Matrix Analysis:
    1. Determinant: det(R) = cos²(θ) + sin²(θ) = 1 (area preservation)
    2. Orthogonality: R * R^T = I (columns are orthonormal)
    3. Eigenvalues: λ = cos(θ) ± i*sin(θ) (complex conjugate pair)
    4. Trace: tr(R) = 2cos(θ) (sum of diagonal elements)
    
    Geometric Properties:
    - Rotation matrices form the special orthogonal group SO(2)
    - Composition: R(α) * R(β) = R(α + β)
    - Inverse: R⁻¹(θ) = R(-θ) = R^T(θ)
    
    Args:
        angle_degrees (float): Rotation angle in degrees
        
    Returns:
        dict: Comprehensive matrix analysis
        
    מחזיר מידע מפורט על מטריצת סיבוב ותכונותיה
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

def validate_rotation_matrix(matrix):
    """
    Validate if a given matrix is a proper 2D rotation matrix.
    
    Validation Criteria:
    1. Shape: Must be 2×2 matrix
    2. Determinant: det(R) ≈ 1 (orientation preserving)
    3. Orthogonality: R * R^T ≈ I (orthonormal columns)
    4. Special Orthogonal: R ∈ SO(2)
    
    Mathematical Properties to Check:
    - ||column₁|| = ||column₂|| = 1 (unit vectors)
    - column₁ · column₂ = 0 (orthogonal)
    - det(R) > 0 (proper rotation, not reflection)
    
    Args:
        matrix (np.ndarray): Matrix to validate
        
    Returns:
        bool: True if valid rotation matrix
        
    בודק אם מטריצה היא מטריצת סיבוב תקינה
    """
    if matrix.shape != (2, 2):
        return False
    
    det = np.linalg.det(matrix)
    if not np.isclose(det, 1.0):
        return False
    
    is_orthogonal = np.allclose(np.dot(matrix, matrix.T), np.eye(2))
    
    return is_orthogonal