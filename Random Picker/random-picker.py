import customtkinter as ctk
import random
import time
from tkinter import messagebox

# Configuração de aparência
ctk.set_appearance_mode("dark")  # Modos: "System" (standard), "Dark", "Light"
ctk.set_default_color_theme("blue")  # Temas: "blue" (standard), "green", "dark-blue"

class RoletaPremium(ctk.CTk):
    def __init__(self):
        super().__init__()

        self.title("Roleta da Sorte Pro")
        self.geometry("500x600")
        self.grid_columnconfigure(0, weight=1)

        # --- Título ---
        self.titulo = ctk.CTkLabel(self, text="SORTEADOR MÁGICO", font=ctk.CTkFont(size=24, weight="bold"))
        self.titulo.pack(pady=(30, 10))

        # --- Área de Entrada ---
        self.frame_input = ctk.CTkFrame(self)
        self.frame_input.pack(pady=10, padx=30, fill="x")

        self.label_input = ctk.CTkLabel(self.frame_input, text="Insira os participantes (separados por vírgula):")
        self.label_input.pack(pady=5)

        self.entry_nomes = ctk.CTkEntry(self.frame_input, placeholder_text="Ex: Alice, Beto, Caio...", height=40)
        self.entry_nomes.pack(pady=10, padx=20, fill="x")

        # --- Display da Roleta ---
        self.display_frame = ctk.CTkFrame(self, fg_color="#1a1a1a", border_width=2, border_color="#3b8ed0")
        self.display_frame.pack(pady=30, padx=50, fill="x")

        self.label_resultado = ctk.CTkLabel(self.display_frame, text="PRONTO?", 
                                            font=ctk.CTkFont(size=32, weight="bold"),
                                            text_color="#3b8ed0", height=150)
        self.label_resultado.pack()

        # --- Botão Girar ---
        self.btn_girar = ctk.CTkButton(self, text="GIRAR ROLETA", command=self.iniciar_animacao,
                                       height=50, font=ctk.CTkFont(size=16, weight="bold"),
                                       fg_color="#2fa572", hover_color="#106a43")
        self.btn_girar.pack(pady=20)

        self.lista_nomes = []

    def iniciar_animacao(self):
        # Limpeza e validação
        texto = self.entry_nomes.get()
        self.lista_nomes = [n.strip() for n in texto.split(",") if n.strip()]

        if len(self.lista_nomes) < 2:
            messagebox.showwarning("Aviso", "Adicione pelo menos 2 nomes para sortear!")
            return

        # Desabilitar botão durante o giro
        self.btn_girar.configure(state="disabled")
        self.rodar(30) # 30 ciclos de animação

    def rodar(self, iterações, delay=50):
        if iterações > 0:
            # Escolhe um nome aleatório para o efeito visual
            nome_da_vez = random.choice(self.lista_nomes)
            self.label_resultado.configure(text=nome_da_vez, text_color=random.choice(["#ffcc00", "#3b8ed0", "#ffffff"]))
            
            # O "delay" aumenta gradualmente para simular a roleta parando (efeito ease-out)
            novo_delay = delay + 10
            self.after(delay, lambda: self.rodar(iterações - 1, novo_delay))
        else:
            # Resultado Final
            vencedor = random.choice(self.lista_nomes)
            self.label_resultado.configure(text=vencedor.upper(), text_color="#2fa572")
            self.btn_girar.configure(state="normal")
            
            # Pequeno popup de celebração
            messagebox.showinfo("Temos um vencedor!", f"🏆 O sorteado foi: {vencedor}")

if __name__ == "__main__":
    app = RoletaPremium()
    app.mainloop()