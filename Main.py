import tkinter as tk
from tkinter import messagebox
import sys
import os
from threading import Thread
import time

class FakeRansomware:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("Sistema Bloqueado - PENTEST")
        self.root.attributes('-fullscreen', True)
        self.root.configure(bg='black')
        self.root.attributes('-topmost', True)
        self.root.focus_set()
        
        # Hacer la ventana no redimensionable y sin bordes
        self.root.overrideredirect(True)
        
        # Contraseña correcta
        self.correct_password = "141821"
        
        self.show_lock_screen()
        
    def center_window(self, width=800, height=600):
        self.root.geometry(f"{width}x{height}")
        self.root.eval('tk::PlaceWindow . center')
    
    def on_closing(self):
        # Prevenir cierre normal
        pass
    
    def kill_shortcuts(self):
        """Deshabilita combinaciones de teclas comunes"""
        self.root.bind('<Alt-F4>', lambda e: "break")
        self.root.bind('<Control-Alt-Delete>', lambda e: "break")
        self.root.bind('<Escape>', lambda e: "break")
        self.root.bind('<Control-c>', lambda e: "break")
    
    def show_lock_screen(self):
        self.kill_shortcuts()
        self.root.protocol("WM_DELETE_WINDOW", self.on_closing)
        
        # Fondo rojo de advertencia (PENTEST)
        canvas = tk.Canvas(self.root, bg='black', highlightthickness=0)
        canvas.pack(fill=tk.BOTH, expand=True)
        
        # Logo/Título grande
        title = canvas.create_text(self.root.winfo_screenwidth()//2, 
                                  self.root.winfo_screenheight()//3,
                                  text="🔒 SISTEMA BLOQUEADO 🔒\n\nPENTEST EN CURSO",
                                  fill='red', font=('Arial', 48, 'bold'),
                                  tags='title')
        
        # Mensaje explicativo
        msg = canvas.create_text(self.root.winfo_screenwidth()//2, 
                                self.root.winfo_screenheight()//2 - 50,
                                text="Este sistema ha sido bloqueado para fines de\n"
                                     "prueba de penetración autorizada.\n\n"
                                     "Ingrese la contraseña para desbloquear:",
                                fill='white', font=('Arial', 20),
                                tags='message')
        
        # Campo de contraseña
        self.password_var = tk.StringVar()
        entry_frame = tk.Frame(canvas, bg='black')
        entry_frame.place(relx=0.5, rely=0.65, anchor='center')
        
        self.password_entry = tk.Entry(entry_frame, textvariable=self.password_var,
                                     font=('Arial', 24), show='*',
                                     width=15, justify='center',
                                     bg='gray20', fg='white',
                                     insertbackground='white')
        self.password_entry.pack(pady=20)
        self.password_entry.focus()
        self.password_entry.bind('<Return>', self.check_password)
        
        # Botón de ingresar
        btn_frame = tk.Frame(canvas, bg='black')
        btn_frame.place(relx=0.5, rely=0.75, anchor='center')
        
        enter_btn = tk.Button(btn_frame, text="INGRESAR", font=('Arial', 20, 'bold'),
                            command=self.check_password, bg='red', fg='white',
                            padx=30, pady=10, relief='flat')
        enter_btn.pack()
        
        # Instrucciones en la parte inferior
        info = canvas.create_text(self.root.winfo_screenwidth()//2, 
                                 self.root.winfo_screenheight() - 80,
                                 text="PENTEST AUTORIZADO - Contraseña de 6 dígitos",
                                 fill='yellow', font=('Arial', 16),
                                 tags='info')
        
        self.root.mainloop()
    
    def check_password(self, event=None):
        password = self.password_var.get()
        
        if password == self.correct_password:
            messagebox.showinfo("¡Desbloqueado!", 
                              f"¡Acceso concedido!\nContraseña correcta: {password}\n\n"
                              "Pentest completado exitosamente.")
            self.unlock_system()
        else:
            messagebox.showerror("Error", "¡Contraseña incorrecta!\nIntente nuevamente.")
            self.password_var.set("")
            self.password_entry.focus()
    
    def unlock_system(self):
        """Desbloquea el sistema"""
        self.root.quit()
        self.root.destroy()
        print("Sistema desbloqueado. Pentest finalizado.")

def main():
    print("=== PENTEST RANSOMWARE SIMULATOR ===")
    print("Contraseña: 141821")
    print("Presione Ctrl+C para salir (en consola)")
    
    try:
        app = FakeRansomware()
    except KeyboardInterrupt:
        print("\nSaliendo...")
        sys.exit(0)

if __name__ == "__main__":
    main()
