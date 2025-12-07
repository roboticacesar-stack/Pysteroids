
import tkinter as tk
import random

ANCHO = 600
ALTO = 800

NAVE_W = 60
NAVE_H = 20
NAVE_Y = ALTO - 60

AST_MIN = 15
AST_MAX = 50

FRAME_MS = 20


# ==========================
#      PANTALLA DE INICIO
# ==========================
class PantallaInicio:
    def __init__(self, root):
        self.root = root
        self.canvas = tk.Canvas(root, width=ANCHO, height=ALTO, bg="black")
        self.canvas.pack()

        self.canvas.create_text(ANCHO//2, 250, text="PYSTEROIDS",
                                fill="cyan", font=("Arial", 48, "bold"))
        self.canvas.create_text(ANCHO//2, 330, text="Un tributo a los clásicos arcade",
                                fill="white", font=("Arial", 16))
        self.canvas.create_text(ANCHO//2, 360, text="Creado por Cesar Mendoza para Pylatino",
                                fill="yellow", font=("Arial", 16))

        self.canvas.create_text(ANCHO//2, 450, text="Presiona cualquier tecla para iniciar",
                                fill="white", font=("Arial", 20))

        self.root.bind("<Key>", self.iniciar_juego)

    def iniciar_juego(self, event):
        self.root.unbind("<Key>")
        self.canvas.destroy()
        Juego(self.root)



# ==========================
#      CLASE JUEGO
# ==========================
class Juego:
    def __init__(self, root):
        self.root = root
        self.canvas = tk.Canvas(root, width=ANCHO, height=ALTO, bg="black")
        self.canvas.pack()

        self.nave_x = ANCHO // 2
        self.nave = self.canvas.create_rectangle(
            self.nave_x - NAVE_W//2, NAVE_Y,
            self.nave_x + NAVE_W//2, NAVE_Y + NAVE_H,
            fill="cyan"
        )

        self.asteroides = []
        self.puntaje = 0
        self.velocidad = 1.0
        self.running = True

        self.canvas_text = self.canvas.create_text(
            10, 10, anchor="nw", fill="white",
            text=f"Puntaje: {self.puntaje}", font=("Arial", 14)
        )

        # Teclas
        self.root.bind("<Left>", self.mover_izq)
        self.root.bind("<Right>", self.mover_der)

        self.root.after(FRAME_MS, self.loop)

    def mover_izq(self, event):
        if not self.running: return
        self.canvas.move(self.nave, -30, 0)

    def mover_der(self, event):
        if not self.running: return
        self.canvas.move(self.nave, 30, 0)

    def crear_asteroide(self):
        r = random.randint(AST_MIN, AST_MAX)
        x = random.randint(r, ANCHO - r)
        obj = self.canvas.create_oval(x - r, -r, x + r, r, fill="gray")
        vy = self.velocidad * (1.2 + random.random())
        self.asteroides.append({"obj": obj, "x": x, "y": -r, "r": r, "vy": vy})

    def loop(self):
        if not self.running:
            return

        # Probabilidad de crear un asteroide
        if random.random() < 0.03:
            self.crear_asteroide()

        # Mover asteroides
        for ast in list(self.asteroides):
            ast["y"] += ast["vy"]
            self.canvas.move(ast["obj"], 0, ast["vy"])

            # Colisión con la nave
            if self.colision(ast):
                self.game_over()
                return

            # Asteroide esquivado
            if ast["y"] - ast["r"] > ALTO:
                self.puntaje += 1
                self.canvas.itemconfig(self.canvas_text, text=f"Puntaje: {self.puntaje}")
                self.canvas.delete(ast["obj"])
                self.asteroides.remove(ast)

                # Aumentar dificultad
                if self.puntaje % 10 == 0:
                    self.velocidad *= 1.15

        # Repetir frame
        self.root.after(FRAME_MS, self.loop)

    def colision(self, ast):
        x1, y1, x2, y2 = self.canvas.coords(self.nave)
        ax1, ay1, ax2, ay2 = self.canvas.coords(ast["obj"])
        return not (x2 < ax1 or ax2 < x1 or y2 < ay1 or ay2 < y1)

    # ==========================
    #        GAME OVER
    # ==========================
    def game_over(self):
        self.running = False

        self.canvas.create_text(
            ANCHO//2, ALTO//2 - 40,
            text="GAME OVER", fill="red", font=("Arial", 40, "bold")
        )
        self.canvas.create_text(
            ANCHO//2, ALTO//2 + 10,
            text=f"Puntaje final: {self.puntaje}", fill="white", font=("Arial", 24)
        )
        self.canvas.create_text(
            ANCHO//2, ALTO//2 + 70,
            text="Presiona R para reiniciar",
            fill="yellow", font=("Arial", 20)
        )

        # Activar tecla R para reiniciar
        self.root.bind("<r>", self.reiniciar)
        self.root.bind("<R>", self.reiniciar)

    # ==========================
    #        REINICIO
    # ==========================
    def reiniciar(self, event):
        self.root.unbind("<r>")
        self.root.unbind("<R>")
        self.canvas.destroy()
        PantallaInicio(self.root)



# ==========================
#          MAIN
# ==========================
if __name__ == "__main__":
    root = tk.Tk()
    root.title("Pysteroids")
    PantallaInicio(root)
    root.mainloop()
