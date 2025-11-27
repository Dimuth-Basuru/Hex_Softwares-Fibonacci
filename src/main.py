from ui.app import FibonacciApp
import tkinter as tk

def main():
    root = tk.Tk()
    app = FibonacciApp(root)
    root.mainloop()

if __name__ == "__main__":
    main()