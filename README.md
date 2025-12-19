# Scientific Calculator
A modern, feature-rich scientific calculator built with Python and CustomTkinter. This calculator provides both basic arithmetic operations and advanced scientific functions with an intuitive, visually appealing interface.

## Features

### Basic Operations
- **Arithmetic**: Addition, subtraction, multiplication, division
- **Decimal Support**: Floating-point calculations
- **Sign Toggle**: Switch between positive and negative numbers
- **Parentheses**: Complex expression grouping
- **Modulo**: Remainder calculations

### Scientific Functions
- **Trigonometry**: sin, cos, tan (input in degrees)
- **Logarithms**: log (base-10), ln (natural logarithm)
- **Power**: x^y exponential calculations
- **Square Root**: √x calculations
- **Factorial**: x! for non-negative integers

### Additional Features
- **Calculation History**: View and track all past calculations
- **Keyboard Support**: Full keyboard shortcuts for quick input
- **Error Handling**: Graceful error messages for invalid operations
- **Modern UI**: Dark theme with color-coded buttons
- **Responsive Display**: Real-time expression preview

## Interface

The calculator features a clean, professional interface with:
- **Navy Blue Background**: Easy on the eyes for extended use
- **Gold Operator Buttons**: Clearly distinguished basic operations
- **White Digit Buttons**: High contrast for easy reading
- **Green Scientific Buttons**: Grouped advanced functions
- **Red Delete/Clear Buttons**: Prominent correction options
- **History Button (⎋)**: Top-right corner for quick access to calculation history

## Installation

### Prerequisites
- Python 3.7 or higher
- pip (Python package installer)

### Setup Instructions

1. **Clone or download this repository**
   ```bash
   cd scientific-calculator
   ```

2. **Install required dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Run the calculator**
   ```bash
   python calculator.py
   ```

## Usage

### Mouse Input
- Click on buttons to input numbers and operators
- Click `=` or press Enter to evaluate expressions
- Click `AC` to clear all input
- Click `DEL` to delete the last character
- Click `⎋` button to view calculation history

### Keyboard Shortcuts
- **Digits**: 0-9
- **Operators**: +, -, *, /, %
- **Decimal**: . (period)
- **Evaluate**: Enter/Return
- **Clear**: Backspace
- **Factorial**: ! (exclamation mark)

### Example Calculations

**Basic Arithmetic**:
```
45 + 23 = 68
100 - 37 = 63
12 × 8 = 96
144 ÷ 12 = 12
```

**Scientific Functions**:
```
sin(30) = 0.5
log(100) = 2
5! = 120
√16 = 4
2^8 = 256
```

**Complex Expressions**:
```
(5 + 3) × 2^3 = 64
sin(45) + cos(45) = 1.4142
```

## Project Structure

```
scientific-calculator/
├── calculator.py       # Main application file
├── requirements.txt    # Python dependencies
└── README.md           # Project documentation
```

## Code Architecture

The application follows object-oriented design principles with three main classes:

### `CalculationLogic`
Handles all mathematical operations and expression management:
- Expression building and evaluation
- Scientific function calculations
- History management
- Result formatting

### `CalculatorUI`
Manages the user interface:
- Button creation and layout
- Display updates
- Event handling
- History window management

### `CalculatorApp`
Main application controller:
- Window initialization
- Component integration
- Application lifecycle management

## Technical Details

- **Framework**: CustomTkinter (modern tkinter wrapper)
- **Math Library**: Python's built-in `math` module
- **Expression Evaluation**: Python's `eval()` with error handling
- **UI Theme**: Dark mode with custom color scheme
- **Window Size**: 500x800 pixels (fixed)

## Color Scheme

| Element | Color | Hex Code |
|---------|-------|----------|
| Primary Background | Navy Blue | #001450 |
| Operator Buttons | Gold | #FBB100 |
| Display Background | Light Gray | #DDE2E5 |
| Scientific Functions | Green | #27AE60 |
| Delete/Clear | Red | #D60000 |
| Digit Buttons | White | #FFFFFF |

## Error Handling

The calculator gracefully handles various error scenarios:
- **Division by zero**: Displays "Error"
- **Invalid mathematical operations**: Displays "Error"
- **Factorial of negative numbers**: Displays "Error"
- **Logarithm of negative numbers**: Displays "Error"
- **Square root of negative numbers**: Displays "Error"

## Future Enhancements

Potential features for future versions:
- Memory functions (M+, M-, MR, MC)
- Radian/Degree toggle for trigonometric functions
- Inverse trigonometric functions (arcsin, arccos, arctan)
- Hyperbolic functions (sinh, cosh, tanh)
- Scientific notation support
- Programmable constants (π, e)
- Expression history replay
- Theme customization options
- Export calculations to file

## Contributing

Contributions are welcome! Feel free to:
- Report bugs
- Suggest new features
- Submit pull requests
- Improve documentation

## License

This project is open-source and available for educational purposes.

## Author

Created as a demonstration of object-oriented programming and modern Python GUI development.

## Acknowledgments

- CustomTkinter library for the modern UI framework
- Python's math library for scientific calculations
- Community feedback and testing