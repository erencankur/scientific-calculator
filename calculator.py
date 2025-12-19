import customtkinter as ctk
import math

# Font Configurations
LARGE_FONT_STYLE = ("Arial", 40, "bold")
SMALL_FONT_STYLE = ("Arial", 16)
DIGITS_FONT_STYLE = ("Arial", 24, "bold")
DEFAULT_FONT_STYLE = ("Arial", 20)
HISTORY_FONT_STYLE = ("Arial", 18)

# Color Palette
DARK_BLUE = "#001450"
GOLD = "#FBB100"
WHITE = "#FFFFFF"
DISPLAY_BG_COLOR = "#DDE2E5"
ADVANCED_OP_COLOR = "#27AE60"
DELETE_COLOR = "#D60000"

class CalculationLogic:
    """
    Handles all calculation logic and expression management. Maintains current expression, total expression, and calculation history.
    """
    
    def __init__(self):
        """Initialize calculator state with empty expressions and history."""
        self.total_expression = ""
        self.current_expression = ""
        self.history = [] 

    def add_to_expression(self, value):
        """Add a digit or decimal point to the current expression."""
        self.current_expression += str(value)

    def append_operator(self, operator):
        """Append an operator to the expression."""
        if self.current_expression:
            self.total_expression += self.current_expression
            self.current_expression = ""
        self.total_expression += operator

    def delete_last(self):
        """Delete the last character from current expression."""
        if self.current_expression:
            self.current_expression = self.current_expression[:-1]

    def clear(self):
        """Clear both current and total expressions."""
        self.current_expression, self.total_expression = "", ""

    def format_result(self, result):
        """Format result as integer if whole number, otherwise as float with 4 decimals."""
        return int(result) if result == int(result) else f"{result:.4f}"

    def evaluate(self):
        """Evaluate the complete expression and store in history."""
        full_expression = self.total_expression + self.current_expression
        if not full_expression:
            return
        
        try:
            result = eval(full_expression)
            formatted_result = self.format_result(result)
            
            # Add to history with formatted symbols
            history_entry = f"{self.format_expression_for_history(full_expression)} = {formatted_result}"
            self.history.append(history_entry)
            
            self.current_expression = str(formatted_result)
            self.total_expression = ""
        except Exception:
            self.current_expression = "Error"
            self.total_expression = ""

    def toggle_sign(self):
        """Toggle positive/negative sign of current expression."""
        if not self.current_expression:
            return
        if self.current_expression.startswith('-'):
            self.current_expression = self.current_expression[1:]
        else:
            self.current_expression = '-' + self.current_expression

    def calculate_sqrt(self):
        """Calculate square root of current expression."""
        if not self.current_expression:
            return
        try:
            result = math.sqrt(float(self.current_expression))
            self.current_expression = str(self.format_result(result))
        except ValueError:
            self.current_expression = "Error"

    def calculate_factorial(self):
        """Calculate factorial of current expression (must be non-negative integer)."""
        if not self.current_expression:
            return
        try:
            result = math.factorial(int(self.current_expression))
            self.current_expression = str(self.format_result(result))
        except (ValueError, TypeError):
            self.current_expression = "Error"
    
    def trigo_sin(self):
        """Calculate sine of current expression (input in degrees)."""
        if not self.current_expression:
            return
        try:
            val = math.radians(float(self.current_expression))
            result = math.sin(val)
            self.current_expression = str(self.format_result(result))
        except ValueError:
            self.current_expression = "Error"

    def trigo_cos(self):
        """Calculate cosine of current expression (input in degrees)."""
        if not self.current_expression:
            return
        try:
            val = math.radians(float(self.current_expression))
            result = math.cos(val)
            self.current_expression = str(self.format_result(result))
        except ValueError:
            self.current_expression = "Error"

    def trigo_tan(self):
        """Calculate tangent of current expression (input in degrees)."""
        if not self.current_expression:
            return
        try:
            val = math.radians(float(self.current_expression))
            result = math.tan(val)
            self.current_expression = str(self.format_result(result))
        except ValueError:
            self.current_expression = "Error"

    def calculate_log(self):
        """Calculate base-10 logarithm of current expression."""
        if not self.current_expression:
            return
        try:
            result = math.log10(float(self.current_expression))
            self.current_expression = str(self.format_result(result))
        except ValueError:
            self.current_expression = "Error"

    def calculate_ln(self):
        """Calculate natural logarithm (base-e) of current expression."""
        if not self.current_expression:
            return
        try:
            result = math.log(float(self.current_expression))
            self.current_expression = str(self.format_result(result))
        except ValueError:
            self.current_expression = "Error"

    def format_expression_for_history(self, expression):
        """Format expression for display in history with readable symbols."""
        return expression.replace("**", "^").replace("/", "÷").replace("*", "×")

class CalculatorUI:
    """
    Manages the user interface for the calculator. Creates and arranges all buttons, display elements, and handles user interactions.
    """
    
    def __init__(self, window, logic):
        """Initialize UI with window and calculation logic."""
        self.window = window
        self.logic = logic
        self.history_window_open = False

        # Main container frame
        self.container_frame = ctk.CTkFrame(window, fg_color=DARK_BLUE, corner_radius=0)
        self.container_frame.pack(expand=True, fill="both")

        # Create display and buttons frames
        self.display_frame = self._create_display_frame()
        self.buttons_frame = self._create_buttons_frame()

        # Create display labels
        self.total_label, self.label = self._create_display_labels()
        
        # Configure grid layout for buttons
        for i in range(5):
            self.buttons_frame.rowconfigure(i, weight=1)
        for i in range(6):
            self.buttons_frame.columnconfigure(i, weight=1)
        
        # Initialize buttons and keyboard bindings
        self._create_all_buttons()
        self._bind_keys()
        
    def _create_display_frame(self):
        """Create the display frame for showing expressions and results."""
        frame = ctk.CTkFrame(self.container_frame, fg_color=DISPLAY_BG_COLOR, corner_radius=12)
        frame.pack(expand=True, fill="both", pady=(0, 10))
        frame.pack_propagate(False)
        return frame

    def _create_buttons_frame(self):
        """Create the frame container for calculator buttons."""
        frame = ctk.CTkFrame(self.container_frame, fg_color="transparent")
        frame.pack(expand=True, fill="both")
        return frame

    def _create_display_labels(self):
        """Create labels for total expression and current expression display."""
        # Label for showing the full expression
        total_label = ctk.CTkLabel(
            self.display_frame, 
            text="", 
            anchor="e", 
            text_color=DARK_BLUE, 
            font=SMALL_FONT_STYLE
        )
        total_label.pack(expand=True, fill='both', padx=24)
        
        # Label for showing current input/result
        label = ctk.CTkLabel(
            self.display_frame, 
            text="", 
            anchor="e", 
            text_color=DARK_BLUE, 
            font=LARGE_FONT_STYLE
        )
        label.pack(expand=True, fill='both', padx=24)
        return total_label, label

    def _update_display(self):
        """Update display labels with current expressions."""
        # Display current expression (limit to 11 characters)
        self.label.configure(text=self.logic.current_expression[:11])
        
        # Format and display total expression with readable symbols
        expression = self.logic.total_expression
        symbol_map = {"/": " \u00F7 ", "*": " \u00D7 ", "**": " ^ "}
        for op, symbol in symbol_map.items():
            expression = expression.replace(op, symbol)
        self.total_label.configure(text=expression)

    def _make_command(self, func, *args):
        """Create a command that executes a function and updates the display."""
        return lambda: (func(*args), self._update_display())

    def _get_op_symbol(self, op):
        """Get the display symbol for an operator."""
        return {"/": "\u00F7", "*": "\u00D7", "**": " ^ "}.get(op, op)

    def _create_button(self, text, command, row, col, style_options=None, parent=None):
        """Create a button with specified properties and place it in the grid."""
        if parent is None:
            parent = self.buttons_frame
        button = ctk.CTkButton(
            parent, 
            text=text, 
            command=command,
            font=DEFAULT_FONT_STYLE, 
            corner_radius=12
        )
        if style_options:
            button.configure(**style_options)
        button.grid(row=row, column=col, sticky="nsew", padx=4, pady=4)

    def _show_history_window(self):
        """Display a window showing calculation history."""
        if self.history_window_open:
            return
        
        # Create history window
        history_win = ctk.CTkToplevel(self.window)
        history_win.title("Calculation History")
        history_win.geometry("300x400")
        history_win.resizable(False, False)

        def on_close():
            """Handle window close event."""
            self.history_window_open = False
            history_win.destroy()
        
        history_win.protocol("WM_DELETE_WINDOW", on_close)
        self.history_window_open = True
        
        # Create scrollable frame for history items
        scroll_frame = ctk.CTkScrollableFrame(history_win, label_text="Past Calculations")
        scroll_frame.pack(expand=True, fill="both", padx=10, pady=10)
        
        # Display history or empty message
        if not self.logic.history:
            ctk.CTkLabel(
                scroll_frame, 
                text="No calculations yet.", 
                font=HISTORY_FONT_STYLE
            ).pack(pady=10)
        else:
            # Display history in reverse order (newest first)
            for item in reversed(self.logic.history):
                ctk.CTkLabel(
                    scroll_frame, 
                    text=item, 
                    font=HISTORY_FONT_STYLE, 
                    anchor="w"
                ).pack(fill="x", padx=10, pady=5)

    def _create_all_buttons(self):
        """Create and arrange all calculator buttons with appropriate styling."""
        # Define button style configurations
        digit_options = {
            "fg_color": WHITE, 
            "text_color": DARK_BLUE, 
            "font": DIGITS_FONT_STYLE, 
            "hover_color": "#EAEAEA"
        }
        op_options = {
            "fg_color": GOLD, 
            "text_color": DARK_BLUE, 
            "font": ("Arial", 20, "bold"), 
            "hover_color": "#FFE082"
        }
        sci_options = {
            "fg_color": ADVANCED_OP_COLOR, 
            "text_color": WHITE, 
            "hover_color": "#2ECC71"
        }
        del_options = {
            "fg_color": DELETE_COLOR, 
            "text_color": WHITE, 
            "hover_color": "#D60000"
        }

        # Create digit, decimal, and sign toggle buttons
        digits = {
            7: (1, 0), 8: (1, 1), 9: (1, 2),
            4: (2, 0), 5: (2, 1), 6: (2, 2),
            1: (3, 0), 2: (3, 1), 3: (3, 2),
            0: (4, 0), '.': (4, 1)
        }
        for digit, pos in digits.items():
            self._create_button(
                str(digit), 
                self._make_command(self.logic.add_to_expression, digit), 
                pos[0], pos[1], 
                digit_options
            )
        self._create_button("+/-", self._make_command(self.logic.toggle_sign), 4, 2, digit_options)
        
        # Create basic operator buttons
        self._create_button(
            self._get_op_symbol("/"), 
            self._make_command(self.logic.append_operator, "/"), 
            0, 3, op_options
        )
        self._create_button(
            self._get_op_symbol("*"), 
            self._make_command(self.logic.append_operator, "*"), 
            1, 3, op_options
        )
        self._create_button(
            self._get_op_symbol("-"), 
            self._make_command(self.logic.append_operator, "-"), 
            2, 3, op_options
        )
        self._create_button(
            self._get_op_symbol("+"), 
            self._make_command(self.logic.append_operator, "+"), 
            3, 3, op_options
        )
        self._create_button("=", self._make_command(self.logic.evaluate), 4, 3, op_options)

        # Create delete and clear buttons
        self._create_button("DEL", self._make_command(self.logic.delete_last), 0, 4, del_options)
        self._create_button("AC", self._make_command(self.logic.clear), 0, 5, del_options)

        # Create scientific function buttons
        # Row 0: Trigonometric functions
        self._create_button("sin", self._make_command(self.logic.trigo_sin), 0, 0, sci_options)
        self._create_button("cos", self._make_command(self.logic.trigo_cos), 0, 1, sci_options)
        self._create_button("tan", self._make_command(self.logic.trigo_tan), 0, 2, sci_options)

        # Logarithmic functions
        self._create_button("log", self._make_command(self.logic.calculate_log), 1, 4, sci_options)
        self._create_button("ln", self._make_command(self.logic.calculate_ln), 1, 5, sci_options)

        # Parentheses and advanced operations
        self._create_button("(", self._make_command(self.logic.append_operator, "("), 2, 4, sci_options)
        self._create_button(")", self._make_command(self.logic.append_operator, ")"), 2, 5, sci_options)
        self._create_button("xʸ", self._make_command(self.logic.append_operator, "**"), 3, 4, sci_options)
        self._create_button("√x", self._make_command(self.logic.calculate_sqrt), 3, 5, sci_options)
        self._create_button("x!", self._make_command(self.logic.calculate_factorial), 4, 4, sci_options)
        self._create_button("%", self._make_command(self.logic.append_operator, "%"), 4, 5, sci_options)        

        # Create history button (floating at top-right)
        history_button = ctk.CTkButton(
            self.container_frame,
            text="⎋",
            command=self._show_history_window,
            fg_color="#DDE2E5",
            hover_color="#E4E7EB",
            text_color=DARK_BLUE,
            font=("Arial", 20, "bold"),
            width=50,
            height=50,
            corner_radius=0
        )
        history_button.place(relx=0.95, rely=0.02, anchor="ne")

    def _bind_keys(self):
        """Bind keyboard shortcuts to calculator functions."""
        # Bind Enter key to evaluate
        self.window.bind("<Return>", lambda event: self._make_command(self.logic.evaluate)())
        # Bind Backspace to clear
        self.window.bind("<BackSpace>", lambda event: self._make_command(self.logic.clear)())
        # Bind digit and decimal keys
        for key in "7894561230.":
            self.window.bind(key, lambda event, d=key: self._make_command(self.logic.add_to_expression, d)())
        # Bind operator keys
        for key in "/*-+%":
            self.window.bind(key, lambda event, o=key: self._make_command(self.logic.append_operator, o)())
        # Bind factorial key
        self.window.bind("!", lambda event: self._make_command(self.logic.calculate_factorial)())


class CalculatorApp:
    """
    Main application class that initializes and runs the calculator. Combines the calculation logic and UI components.
    """
    
    def __init__(self):
        """Initialize the calculator application."""
        # Set dark mode appearance
        ctk.set_appearance_mode("Dark")
        
        # Create main window
        self.window = ctk.CTk()
        self.window.geometry("500x800")
        self.window.resizable(0, 0)
        self.window.title("Scientific Calculator")
        
        # Initialize calculation logic
        self.logic = CalculationLogic()
        
        # Initialize user interface
        self.ui = CalculatorUI(self.window, self.logic)
    
    def run(self):
        """Start the calculator application."""
        self.window.mainloop()

if __name__ == "__main__":
    app = CalculatorApp()
    app.run()