import tkinter as tk
from tkinter import messagebox
import math


class Calculator:
    def __init__(self, root):
        self.root = root
        self.root.title("科学计算器")
        self.root.geometry("480x600")
        self.root.resizable(False, False)
        
        self.expression = ""
        self.result = ""
        self.is_new_calculation = True
        
        self._create_display()
        self._create_buttons()
        self._bind_keys()
    
    def _create_display(self):
        display_frame = tk.Frame(self.root, bg="#282c34", padx=10, pady=10)
        display_frame.pack(fill=tk.X)
        
        self.expression_label = tk.Label(
            display_frame, 
            text="", 
            font=("Arial", 12), 
            bg="#282c34", 
            fg="#abb2bf",
            anchor="e"
        )
        self.expression_label.pack(fill=tk.X)
        
        self.display_var = tk.StringVar()
        self.display_var.set("0")
        
        self.display = tk.Entry(
            display_frame,
            textvariable=self.display_var,
            font=("Arial", 24, "bold"),
            bg="#282c34",
            fg="#ffffff",
            justify="right",
            bd=0,
            readonlybackground="#282c34",
            state="readonly"
        )
        self.display.pack(fill=tk.X, ipady=15)
    
    def _create_buttons(self):
        button_frame = tk.Frame(self.root, bg="#282c34")
        button_frame.pack(fill=tk.BOTH, expand=True, padx=5, pady=5)
        
        buttons = [
            ('C', 'CE', '√', 'x²', '÷'),
            ('sin', 'cos', 'tan', 'log', '('),
            ('7', '8', '9', '×', ')'),
            ('4', '5', '6', '-', '^'),
            ('1', '2', '3', '+', 'π'),
            ('0', '.', '±', '=', 'e')
        ]
        
        colors = {
            'number': {'bg': '#3a3f4b', 'fg': '#ffffff'},
            'operator': {'bg': '#e06c75', 'fg': '#ffffff'},
            'function': {'bg': '#56b6c2', 'fg': '#ffffff'},
            'control': {'bg': '#d19a66', 'fg': '#ffffff'},
            'equals': {'bg': '#98c379', 'fg': '#1e1e1e'}
        }
        
        for row_idx, row in enumerate(buttons):
            for col_idx, btn_text in enumerate(row):
                btn_type = self._get_button_type(btn_text)
                btn_color = colors.get(btn_type, colors['number'])
                
                btn = tk.Button(
                    button_frame,
                    text=btn_text,
                    font=("Arial", 14, "bold"),
                    bg=btn_color['bg'],
                    fg=btn_color['fg'],
                    bd=0,
                    relief=tk.FLAT,
                    cursor="hand2",
                    activebackground="#4b5263"
                )
                btn.config(command=lambda t=btn_text: self._on_button_click(t))
                btn.grid(row=row_idx, column=col_idx, padx=3, pady=3, sticky="nsew")
        
        for i in range(6):
            button_frame.rowconfigure(i, weight=1)
        for i in range(5):
            button_frame.columnconfigure(i, weight=1)
    
    def _get_button_type(self, text):
        if text in '0123456789.':
            return 'number'
        elif text in '+-×÷^':
            return 'operator'
        elif text in ('sin', 'cos', 'tan', 'log', '√', 'x²', 'π', 'e', '±'):
            return 'function'
        elif text in ('C', 'CE', '('):
            return 'control'
        elif text == '=':
            return 'equals'
        else:
            return 'number'
    
    def _bind_keys(self):
        self.root.bind('<Key>', self._on_key_press)
    
    def _on_key_press(self, event):
        key = event.keysym
        
        key_map = {
            '0': '0', '1': '1', '2': '2', '3': '3', '4': '4',
            '5': '5', '6': '6', '7': '7', '8': '8', '9': '9',
            '.': '.',
            'plus': '+', 'minus': '-',
            'asterisk': '×', 'slash': '÷',
            'Return': '=', 'KP_Enter': '=',
            'Escape': 'C', 'BackSpace': 'CE',
            'parenleft': '(', 'parenright': ')',
            'asciicircum': '^'
        }
        
        if key in key_map:
            self._on_button_click(key_map[key])
    
    def _on_button_click(self, text):
        if text == '=':
            self._calculate_result()
        elif text == 'C':
            self._clear_all()
        elif text == 'CE':
            self._clear_entry()
        elif text == '±':
            self._toggle_sign()
        elif text == '√':
            self._square_root()
        elif text == 'x²':
            self._square()
        elif text == 'sin':
            self._sine()
        elif text == 'cos':
            self._cosine()
        elif text == 'tan':
            self._tangent()
        elif text == 'log':
            self._logarithm()
        elif text == 'π':
            self._append_pi()
        elif text == 'e':
            self._append_e()
        else:
            self._append_to_expression(text)
    
    def _append_to_expression(self, text):
        if self.is_new_calculation and text not in '+-×÷^)':
            self.expression = ""
            self.is_new_calculation = False
        
        if text in '0123456789':
            if self.result != "" and not self.expression.endswith(('+', '-', '×', '÷', '^', '(')):
                self.expression = text
            else:
                self.expression += text
        elif text == '.':
            parts = self.expression.split('+')
            parts = [p.split('-') for p in parts]
            parts = [item for sublist in parts for item in sublist]
            parts = [p.split('×') for p in parts]
            parts = [item for sublist in parts for item in sublist]
            parts = [p.split('÷') for p in parts]
            parts = [item for sublist in parts for item in sublist]
            parts = [p.split('^') for p in parts]
            parts = [item for sublist in parts for item in sublist]
            parts = [p.split('(') for p in parts]
            parts = [item for sublist in parts for item in sublist]
            parts = [p.split(')') for p in parts]
            parts = [item for sublist in parts for item in sublist]
            
            last_part = parts[-1] if parts else ""
            
            if '.' not in last_part:
                if last_part == "" or last_part in '+-×÷^()':
                    self.expression += "0."
                else:
                    self.expression += "."
        elif text in '+-×÷^':
            if self.expression and self.expression[-1] not in '+-×÷^(':
                self.expression += text
            elif not self.expression and text == '-':
                self.expression += text
        elif text in '()':
            if text == '(':
                if self.expression and self.expression[-1] in '0123456789)':
                    self.expression += '×'
                self.expression += '('
            else:
                open_count = self.expression.count('(')
                close_count = self.expression.count(')')
                if close_count < open_count and self.expression and self.expression[-1] not in '+-×÷^(':
                    self.expression += ')'
        
        self._update_display()
        self.result = ""
    
    def _clear_all(self):
        self.expression = ""
        self.result = ""
        self.is_new_calculation = True
        self._update_display()
    
    def _clear_entry(self):
        if self.result != "":
            self._clear_all()
        else:
            if len(self.expression) > 0:
                if self.expression.endswith('sin'):
                    self.expression = self.expression[:-3]
                elif self.expression.endswith(('cos', 'tan', 'log')):
                    self.expression = self.expression[:-3]
                elif self.expression.endswith(('√', 'π', 'e')):
                    self.expression = self.expression[:-1]
                else:
                    self.expression = self.expression[:-1]
            self._update_display()
    
    def _toggle_sign(self):
        current = self.display_var.get()
        if current and current != '0':
            try:
                value = float(current)
                value = -value
                if value.is_integer():
                    self.result = str(int(value))
                else:
                    self.result = str(value)
                self._update_display()
                self.is_new_calculation = True
            except:
                pass
    
    def _square_root(self):
        try:
            current = self._get_current_value()
            if current >= 0:
                result = math.sqrt(current)
                self._set_result(result)
            else:
                self._show_error("错误", "负数不能开平方")
        except:
            self._show_error("错误", "计算错误")
    
    def _square(self):
        try:
            current = self._get_current_value()
            result = current ** 2
            self._set_result(result)
        except:
            self._show_error("错误", "计算错误")
    
    def _sine(self):
        try:
            current = self._get_current_value()
            radians = math.radians(current)
            result = math.sin(radians)
            self._set_result(result)
        except:
            self._show_error("错误", "计算错误")
    
    def _cosine(self):
        try:
            current = self._get_current_value()
            radians = math.radians(current)
            result = math.cos(radians)
            self._set_result(result)
        except:
            self._show_error("错误", "计算错误")
    
    def _tangent(self):
        try:
            current = self._get_current_value()
            radians = math.radians(current)
            result = math.tan(radians)
            self._set_result(result)
        except:
            self._show_error("错误", "计算错误")
    
    def _logarithm(self):
        try:
            current = self._get_current_value()
            if current > 0:
                result = math.log10(current)
                self._set_result(result)
            else:
                self._show_error("错误", "对数运算的参数必须大于0")
        except:
            self._show_error("错误", "计算错误")
    
    def _append_pi(self):
        if self.is_new_calculation:
            self.expression = ""
            self.is_new_calculation = False
        
        if self.expression and self.expression[-1] in '0123456789.)':
            self.expression += '×'
        
        self.expression += str(math.pi)
        self._update_display()
        self.result = ""
    
    def _append_e(self):
        if self.is_new_calculation:
            self.expression = ""
            self.is_new_calculation = False
        
        if self.expression and self.expression[-1] in '0123456789.)':
            self.expression += '×'
        
        self.expression += str(math.e)
        self._update_display()
        self.result = ""
    
    def _get_current_value(self):
        if self.result != "":
            return float(self.result)
        elif self.expression != "":
            try:
                return float(self.expression)
            except:
                return self._evaluate_expression(self.expression)
        return 0.0
    
    def _evaluate_expression(self, expr):
        try:
            temp_expr = expr
            temp_expr = temp_expr.replace('×', '*')
            temp_expr = temp_expr.replace('÷', '/')
            temp_expr = temp_expr.replace('^', '**')
            
            open_count = temp_expr.count('(')
            close_count = temp_expr.count(')')
            for _ in range(open_count - close_count):
                temp_expr += ')'
            
            result = eval(temp_expr)
            return float(result)
        except:
            raise ValueError("无法计算表达式")
    
    def _set_result(self, result):
        if result.is_integer():
            self.result = str(int(result))
        else:
            self.result = str(result)
        self._update_display()
        self.is_new_calculation = True
    
    def _calculate_result(self):
        if not self.expression:
            return
        
        try:
            expr = self.expression
            expr = expr.replace('×', '*')
            expr = expr.replace('÷', '/')
            expr = expr.replace('^', '**')
            
            open_count = expr.count('(')
            close_count = expr.count(')')
            for _ in range(open_count - close_count):
                expr += ')'
            
            result = eval(expr)
            
            if isinstance(result, float) and result.is_integer():
                result = int(result)
            
            self.result = str(result)
            self._update_display()
            self.is_new_calculation = True
            
        except ZeroDivisionError:
            self._show_error("错误", "不能除以零")
        except SyntaxError:
            self._show_error("错误", "表达式语法错误")
        except Exception as e:
            self._show_error("错误", f"计算错误: {str(e)}")
    
    def _update_display(self):
        display_text = self.result if self.result else self.expression if self.expression else "0"
        
        if len(display_text) > 20:
            try:
                value = float(display_text)
                display_text = f"{value:.10g}"
            except:
                pass
        
        self.display_var.set(display_text)
        self.expression_label.config(text=self.expression)
    
    def _show_error(self, title, message):
        messagebox.showerror(title, message)


def main():
    root = tk.Tk()
    app = Calculator(root)
    root.mainloop()


if __name__ == "__main__":
    main()
