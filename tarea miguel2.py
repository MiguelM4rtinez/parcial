import tkinter as tk
from tkinter import messagebox

def abrir_ventana_circulo():
    ventana = tk.Toplevel()
    ventana.title("Área de un Círculo")

    tk.Label(ventana, text="Radio:").grid(row=0, column=0)
    entrada_radio = tk.Entry(ventana)
    entrada_radio.grid(row=0, column=1)

    def calcular():
        try:
            radio = float(entrada_radio.get())
            area = 3.1416 * (radio ** 2)
            messagebox.showinfo("Resultado", f"Área del círculo: {area:.2f}")
        except ValueError:
            messagebox.showerror("Error", "Por favor ingrese un número válido")

    tk.Button(ventana, text="Calcular", command=calcular).grid(row=1, columnspan=2)

def abrir_ventana_cuadrado():
    ventana = tk.Toplevel()
    ventana.title("Área de un Cuadrado")

    tk.Label(ventana, text="Lado:").grid(row=0, column=0)
    entrada_lado = tk.Entry(ventana)
    entrada_lado.grid(row=0, column=1)

    def calcular():
        try:
            lado = float(entrada_lado.get())
            area = lado ** 2
            messagebox.showinfo("Resultado", f"Área del cuadrado: {area:.2f}")
        except ValueError:
            messagebox.showerror("Error", "Ingrese un número válido")

    tk.Button(ventana, text="Calcular", command=calcular).grid(row=1, columnspan=2)

def abrir_ventana_rectangulo():
    ventana = tk.Toplevel()
    ventana.title("Área de un Rectángulo")

    tk.Label(ventana, text="Base:").grid(row=0, column=0)
    entrada_base = tk.Entry(ventana)
    entrada_base.grid(row=0, column=1)

    tk.Label(ventana, text="Altura:").grid(row=1, column=0)
    entrada_altura = tk.Entry(ventana)
    entrada_altura.grid(row=1, column=1)

    def calcular():
        try:
            base = float(entrada_base.get())
            altura = float(entrada_altura.get())
            area = base * altura
            messagebox.showinfo("Resultado", f"Área del rectángulo: {area:.2f}")
        except ValueError:
            messagebox.showerror("Error", "Ingrese números válidos")

    tk.Button(ventana, text="Calcular", command=calcular).grid(row=2, columnspan=2)

def abrir_ventana_triangulo():
    ventana = tk.Toplevel()
    ventana.title("Área de un Triángulo")

    tk.Label(ventana, text="Base:").grid(row=0, column=0)
    entrada_base = tk.Entry(ventana)
    entrada_base.grid(row=0, column=1)

    tk.Label(ventana, text="Altura:").grid(row=1, column=0)
    entrada_altura = tk.Entry(ventana)
    entrada_altura.grid(row=1, column=1)

    def calcular():
        try:
            base = float(entrada_base.get())
            altura = float(entrada_altura.get())
            area = (base * altura) / 2
            messagebox.showinfo("Resultado", f"Área del triángulo: {area:.2f}")
        except ValueError:
            messagebox.showerror("Error", "Ingrese números válidos")

    tk.Button(ventana, text="Calcular", command=calcular).grid(row=2, columnspan=2)

# Ventana principal
ventana_principal = tk.Tk()
ventana_principal.title("Calculadora de Áreas")

tk.Label(ventana_principal, text="¿Qué cálculo deseas realizar?").pack(pady=10)

tk.Button(ventana_principal, text="Área de un Círculo", width=25, command=abrir_ventana_circulo).pack(pady=5)
tk.Button(ventana_principal, text="Área de un Cuadrado", width=25, command=abrir_ventana_cuadrado).pack(pady=5)
tk.Button(ventana_principal, text="Área de un Rectángulo", width=25, command=abrir_ventana_rectangulo).pack(pady=5)
tk.Button(ventana_principal, text="Área de un Triángulo", width=25, command=abrir_ventana_triangulo).pack(pady=5)

ventana_principal.mainloop()
