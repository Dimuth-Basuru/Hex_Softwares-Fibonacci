import tkinter as tk
from tkinter import ttk, messagebox
from fibonacci_generator import fibonacci_list, is_fibonacci_number, Fibonacci

class FibonacciApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Fibonacci Generator")
        self.root.geometry("700x600")
        self.root.configure(bg="#f0f0f0")
        
        self.setup_ui()
    
    def setup_ui(self):
        # Title
        title = tk.Label(
            self.root,
            text="Fibonacci Number Generator",
            font=("Helvetica", 18, "bold"),
            bg="#f0f0f0"
        )
        title.pack(pady=20)
        
        # Main frame
        main_frame = ttk.Frame(self.root)
        main_frame.pack(fill="both", expand=True, padx=20, pady=20)
        
        # Tab widget
        notebook = ttk.Notebook(main_frame)
        notebook.pack(fill="both", expand=True)
        
        # Tab 1: Generate N numbers
        self.tab1_generate_n(notebook)
        
        # Tab 2: Generate up to max value
        self.tab2_generate_max(notebook)
        
        # Tab 3: Check Fibonacci number
        self.tab3_check_fibonacci(notebook)
    
    def tab1_generate_n(self, notebook):
        frame = ttk.Frame(notebook)
        notebook.add(frame, text="Generate N Numbers")
        
        ttk.Label(frame, text="How many Fibonacci numbers?", font=("Helvetica", 10)).pack(pady=10)
        
        entry_frame = ttk.Frame(frame)
        entry_frame.pack(pady=10)
        
        self.entry_n = ttk.Entry(entry_frame, width=15)
        self.entry_n.pack(side="left", padx=5)
        self.entry_n.insert(0, "10")
        
        ttk.Button(entry_frame, text="Generate", command=self.generate_n).pack(side="left", padx=5)
        
        # Result text widget
        self.text_n = tk.Text(frame, height=15, width=60)
        self.text_n.pack(pady=10, padx=10, fill="both", expand=True)
        
        scrollbar = ttk.Scrollbar(frame, orient="vertical", command=self.text_n.yview)
        self.text_n.config(yscroll=scrollbar.set)
    
    def tab2_generate_max(self, notebook):
        frame = ttk.Frame(notebook)
        notebook.add(frame, text="Generate up to Max Value")
        
        ttk.Label(frame, text="Enter maximum value:", font=("Helvetica", 10)).pack(pady=10)
        
        entry_frame = ttk.Frame(frame)
        entry_frame.pack(pady=10)
        
        self.entry_max = ttk.Entry(entry_frame, width=15)
        self.entry_max.pack(side="left", padx=5)
        self.entry_max.insert(0, "100")
        
        ttk.Button(entry_frame, text="Generate", command=self.generate_max).pack(side="left", padx=5)
        
        # Result text widget
        self.text_max = tk.Text(frame, height=15, width=60)
        self.text_max.pack(pady=10, padx=10, fill="both", expand=True)
    
    def tab3_check_fibonacci(self, notebook):
        frame = ttk.Frame(notebook)
        notebook.add(frame, text="Check Number")
        
        ttk.Label(frame, text="Enter a number to check:", font=("Helvetica", 10)).pack(pady=10)
        
        entry_frame = ttk.Frame(frame)
        entry_frame.pack(pady=10)
        
        self.entry_check = ttk.Entry(entry_frame, width=15)
        self.entry_check.pack(side="left", padx=5)
        
        ttk.Button(entry_frame, text="Check", command=self.check_fibonacci).pack(side="left", padx=5)
        
        # Result label
        self.label_check = tk.Label(frame, text="", font=("Helvetica", 12), fg="blue")
        self.label_check.pack(pady=20)
    
    def generate_n(self):
        try:
            n = int(self.entry_n.get())
            if n < 0:
                messagebox.showerror("Error", "Please enter a positive number")
                return
            
            result = fibonacci_list(n)
            self.text_n.delete("1.0", "end")
            self.text_n.insert("1.0", f"First {n} Fibonacci numbers:\n\n{result}\n\nTotal: {len(result)} numbers")
        except ValueError:
            messagebox.showerror("Error", "Please enter a valid integer")
    
    def generate_max(self):
        try:
            max_val = int(self.entry_max.get())
            if max_val < 0:
                messagebox.showerror("Error", "Please enter a positive number")
                return
            
            fib = Fibonacci(max_value=max_val)
            result = list(fib)
            
            self.text_max.delete("1.0", "end")
            self.text_max.insert("1.0", f"Fibonacci numbers up to {max_val}:\n\n{result}\n\nTotal: {len(result)} numbers")
        except ValueError:
            messagebox.showerror("Error", "Please enter a valid integer")
    
    def check_fibonacci(self):
        try:
            num = int(self.entry_check.get())
            if is_fibonacci_number(num):
                self.label_check.config(text=f"✓ {num} IS a Fibonacci number!", fg="green")
            else:
                self.label_check.config(text=f"✗ {num} is NOT a Fibonacci number!", fg="red")
        except ValueError:
            messagebox.showerror("Error", "Please enter a valid integer")

if __name__ == "__main__":
    root = tk.Tk()
    app = FibonacciApp(root)
    root.mainloop()