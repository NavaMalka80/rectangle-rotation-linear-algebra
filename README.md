# 🔄 Rectangle Rotation - Linear Algebra Visualization

An interactive educational tool that demonstrates fundamental principles of linear algebra through real-time 2D rectangle rotation visualization.

*כלי חינוכי אינטראקטיבי המדגים עקרונות יסודיים באלגברה לינארית דרך ויזואליזציה של סיבוב מלבן דו-ממדי*

![Python](https://img.shields.io/badge/python-v3.7+-blue.svg)
![Matplotlib](https://img.shields.io/badge/matplotlib-v3.5+-green.svg)
![NumPy](https://img.shields.io/badge/numpy-v1.21+-orange.svg)
![License](https://img.shields.io/badge/license-MIT-blue.svg)

## 📐 Mathematical Foundation

This program visualizes the mathematical concepts behind **2D rotation matrices** and **linear transformations**:

### Rotation Matrix Theory
```
R(θ) = | cos(θ)  -sin(θ) |
       | sin(θ)   cos(θ) |
```

### Vector Transformation
```
v' = R(θ) * v
where v' is the rotated vector, R(θ) is the rotation matrix, and v is the original vector
```

### Key Mathematical Properties
- **Orthogonal Matrix**: R^T = R^(-1)
- **Determinant**: det(R) = 1 (area preservation)
- **Length Preservation**: ||R*v|| = ||v||
- **Angle Preservation**: Maintains geometric relationships

*התוכנית מדגימה את העקרונות המתמטיים של מטריצות סיבוב וטרנספורמציות לינאריות דו-ממדיות*

## ✨ Features

### 🎮 Interactive Controls
- **Play/Pause Button**: Start and stop animation manually
- **Reset Button**: Return to initial position (0°)
- **Speed Slider**: Adjust animation speed in real-time
- **Manual Control**: No automatic animation start

### 📊 Real-time Display
- **Rotation Matrix Values**: Live display of cos(θ) and sin(θ) components
- **Angle Information**: Both degrees and radians
- **Fixed Scaling**: Consistent vector and point sizes
- **Coordinate System**: Clear axis references

### 🔬 Educational Value
- **Matrix-Vector Multiplication**: Visual demonstration of linear algebra operations
- **Geometric Transformations**: Understanding rotation as a linear transformation
- **Mathematical Properties**: Explore orthogonality, determinants, and preservation properties

*תכונות אינטראקטיביות כוללות כפתורי הפעלה/עצירה, הצגת מטריצות בזמן אמת, וערך חינוכי למתמטיקה*

## 🚀 Installation and Setup

### Prerequisites
- Python 3.7 or higher
- pip (Python package manager)

### Dependencies
```bash
pip install numpy matplotlib
```

### Quick Start
1. **Clone the repository**:
   ```bash
   git clone https://github.com/your-username/rectangle-rotation-linear-algebra.git
   cd rectangle-rotation-linear-algebra
   ```

2. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

3. **Run the program**:
   ```bash
   python main.py
   ```

*התקנה פשוטה: שכפול הפרויקט, התקנת תלויות, והפעלת התוכנית*

## 📁 Project Structure

```
rectangle-rotation-linear-algebra/
├── main.py                 # Main program with interactive controls
├── linear_algebra.py       # Mathematical functions and matrix operations
├── visualization.py        # Display and rendering functions
├── rectangle_data.py       # Configuration and data definitions
├── requirements.txt        # Python dependencies
├── README.md              # This documentation
└── .gitignore             # Git ignore rules
```

### Module Descriptions

#### 🧮 `linear_algebra.py`
Core mathematical operations implementing:
- **Rotation Matrix Creation**: Manual construction of 2D rotation matrices
- **Vector Transformations**: Matrix-vector multiplication operations
- **Geometric Operations**: Rectangle rotation and validation functions
- **Mathematical Analysis**: Matrix properties and validation

#### 🎨 `visualization.py`
Display and rendering system featuring:
- **Fixed Scaling**: Consistent vector and point sizes throughout animation
- **Real-time Updates**: Smooth animation with customizable speed
- **Mathematical Display**: Live matrix values and angle information
- **Clean Interface**: Professional visualization with clear labeling

#### 📊 `rectangle_data.py`
Configuration and data management:
- **Rectangle Definition**: Initial corner coordinates and dimensions
- **Display Settings**: Colors, fonts, and layout parameters
- **Animation Parameters**: Speed, step size, and control settings
- **Theme Management**: Color schemes and styling options

*מבנה מודולרי המאפשר תחזוקה קלה והרחבה עתידית*

## 🎯 Usage Examples

### Basic Usage
```python
from linear_algebra import create_rotation_matrix, rotate_rectangle
from rectangle_data import INITIAL_RECTANGLE_CORNERS

# Create rotation matrix for 45 degrees
matrix = create_rotation_matrix(45)
print(f"Rotation Matrix:\n{matrix}")

# Rotate rectangle
rotated_corners = rotate_rectangle(INITIAL_RECTANGLE_CORNERS, 45)
print(f"Rotated corners: {rotated_corners}")
```

### Interactive Mode
```bash
python main.py
# Select option 2: "Run interactive animation"
# Use Play/Pause button to control animation
# Adjust speed with slider
# Reset to start position anytime
```

### Matrix Analysis
```python
from linear_algebra import get_rotation_matrix_info

info = get_rotation_matrix_info(90)
print(f"Determinant: {info['determinant']}")
print(f"Is orthogonal: {info['is_orthogonal']}")
```

*דוגמאות שימוש מעשיות לפונקציות השונות במערכת*

## 🧪 Educational Applications

### 📚 Mathematics Courses
- **Linear Algebra**: Matrix operations and transformations
- **Analytic Geometry**: Coordinate transformations and rotations
- **Trigonometry**: Sine and cosine in geometric contexts
- **Computer Graphics**: 2D transformations and rendering

### 🎓 Learning Objectives
Students will understand:
- How rotation matrices preserve geometric properties
- The relationship between trigonometric functions and rotation
- Matrix-vector multiplication in geometric contexts
- The concept of linear transformations and their properties

### 💻 Programming Concepts
- **Modular Design**: Clean separation of mathematical logic and visualization
- **Interactive Programming**: Event-driven programming with matplotlib widgets
- **Mathematical Computing**: Using NumPy for linear algebra operations
- **Data Visualization**: Creating educational scientific visualizations

*יישומים חינוכיים במתמטיקה, גיאומטריה, וגרפיקה ממוחשבת*

## ⚙️ Configuration

### Animation Settings
Modify `rectangle_data.py` to customize:

```python
ROTATION_SETTINGS = {
    'step_size': 5,           # Degrees per animation step
    'animation_speed': 0.1,   # Delay between frames (seconds)
    'continuous_rotation': True,  # Loop animation
    'show_trail': False       # Show rotation trail
}
```

### Display Customization
```python
COLORS = {
    'corner_color': 'red',    # Rectangle corner points
    'line_color': 'gray',     # Rectangle edges
    'center_color': 'blue',   # Origin point
    # ... more color options
}
```

### Mathematical Parameters
```python
INITIAL_RECTANGLE_CORNERS = [
    np.array([-2.0, -1.0]),  # Bottom-left
    np.array([2.0, -1.0]),   # Bottom-right
    np.array([2.0, 1.0]),    # Top-right
    np.array([-2.0, 1.0])    # Top-left
]
```

*הגדרות ניתנות להתאמה אישית לפי הצורך החינוכי*

## 🔧 Technical Details

### Fixed Scaling Implementation
The program maintains consistent visual scaling by:
- **Fixed Plot Limits**: `xlim(-4.5, 4.5)` and `ylim(-4.5, 4.5)`
- **Constant Point Sizes**: `scatter(s=80)` for all corner points
- **Fixed Line Widths**: `linewidth=2` for all rectangle edges
- **Aspect Ratio**: `set_aspect('equal', adjustable='box')`

### Interactive Control System
Built using matplotlib widgets:
- **Button Widgets**: Play/Pause and Reset functionality
- **Slider Widgets**: Real-time speed adjustment
- **Timer System**: Controlled animation loop with proper cleanup
- **Event Handling**: Responsive user interface

### Mathematical Accuracy
- **Double Precision**: NumPy float64 for all calculations
- **Matrix Validation**: Orthogonality and determinant checking
- **Angle Conversion**: Precise degrees to radians transformation
- **Error Handling**: Robust validation for all mathematical operations

*פרטים טכניים על המימוש והדיוק המתמטי*

## 🤝 Contributing

We welcome contributions! Please follow these guidelines:

### Getting Started
1. Fork the repository
2. Create a feature branch: `git checkout -b feature/amazing-feature`
3. Make your changes with clear commit messages
4. Add tests for new functionality
5. Update documentation as needed
6. Submit a pull request

### Code Standards
- **Documentation**: Add comprehensive docstrings for all functions
- **Mathematical Accuracy**: Verify all mathematical implementations
- **Code Style**: Follow PEP 8 Python style guidelines
- **Educational Value**: Ensure changes maintain or enhance learning objectives

### Areas for Contribution
- **3D Extensions**: Extend to 3D rotations and transformations
- **Additional Shapes**: Support for other geometric shapes
- **Animation Export**: GIF and video export functionality
- **Performance Optimization**: Faster rendering for complex scenes
- **Educational Content**: More interactive tutorials and examples

*הזמנה לתרומה עם הנחיות ברורות לפיתוח*

## 🐛 Troubleshooting

### Common Issues

#### Animation Not Starting
- **Solution**: Click the "Play" button to start animation manually
- **Reason**: Animation is controlled by user input, not automatic

#### Figure Window Freezing
- **Solution**: Close window and restart program
- **Prevention**: Use Ctrl+C for clean termination

#### Import Errors
- **Solution**: Install required dependencies: `pip install numpy matplotlib`
- **Check**: Verify Python version is 3.7 or higher

#### Display Scaling Issues
- **Solution**: Update matplotlib: `pip install --upgrade matplotlib`
- **Alternative**: Try different backend: `matplotlib.use('TkAgg')`

### Platform-Specific Notes
- **Windows**: May require Visual C++ redistributables for NumPy
- **macOS**: Ensure Xcode command line tools are installed
- **Linux**: Install python3-tk for tkinter backend support

*פתרונות לבעיות נפוצות ותמיכה טכנית*

## 📜 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

*הפרויקט זמין תחת רישיון MIT לשימוש חופשי*

## 🙏 Acknowledgments

### Learning Resources That Helped Me
- Linear algebra textbooks and online courses
- Python scientific computing documentation  
- Mathematics visualization examples and tutorials
- Stack Overflow community for troubleshooting

### Tools and Libraries
- **NumPy**: For mathematical operations and matrix handling
- **Matplotlib**: For visualization and interactive controls
- **Python**: For clear, educational code structure

*משאבי הלמידה והכלים שעזרו לי ליצור את הפרויקט*

## 📞 Contact and Support

- **GitHub Issues**: [Project Issues Page](https://github.com/your-username/rectangle-rotation-linear-algebra/issues)
- **Discussions**: [GitHub Discussions](https://github.com/your-username/rectangle-rotation-linear-algebra/discussions)
- **Documentation**: [Wiki Pages](https://github.com/your-username/rectangle-rotation-linear-algebra/wiki)

### Getting Help
1. Check this README for common solutions
2. Search existing GitHub issues
3. Create a new issue with:
   - Clear problem description
   - Steps to reproduce
   - System information (OS, Python version)
   - Error messages or screenshots

*מידע ליצירת קשר וקבלת תמיכה*

---

⭐ **If this project helped you learn linear algebra concepts, please give it a star on GitHub!**

*אם הפרויקט עזר לך ללמוד אלגברה לינארית, אנא תן כוכב בגיטהאב!*

---
