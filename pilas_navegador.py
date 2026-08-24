"""
=====================================================================
CASO DE ESTUDIO: PILAS (STACKS) — Historial de un navegador web
=====================================================================
Un navegador usa DOS PILAS para los botones "Atrás" / "Adelante":

  pila_atras     -> paginas ya visitadas
  pila_adelante  -> paginas de las que retrocediste

Reglas (LIFO: el ultimo que entra es el primero que sale):
  - Navegar a un sitio nuevo   -> apila la pagina actual en ATRAS
                                   y vacia ADELANTE
  - Boton Atrás                -> saca el tope de ATRAS y lo muestra;
                                   la pagina que dejas se apila en ADELANTE
  - Boton Adelante              -> saca el tope de ADELANTE y lo muestra;
                                   la pagina que dejas se apila en ATRAS

En Python, una lista YA es una pila:
    pila.append(x)   -> apilar
    pila.pop()        -> desapilar (quita y devuelve el ultimo)
    pila[-1]           -> ver el tope sin sacarlo
=====================================================================
"""

import tkinter as tk

# ---------------------- Colores y tipografia ----------------------
FONDO = "#0f1626"
PANEL = "#171f33"
TARJETA = "#212c46"
TOPE = "#ff8a5c"
ACENTO = "#4fd6c0"
LILA = "#7c8cff"
ROJO = "#e8607a"
TEXTO = "#eef1fb"
GRIS = "#8b93b3"

FUENTE_TITULO = ("Georgia", 20, "bold")
FUENTE_URL = ("Consolas", 13, "bold")
FUENTE_LABEL = ("Helvetica", 10, "bold")
FUENTE_ITEM = ("Consolas", 10)
FUENTE_CHICA = ("Helvetica", 9)

SITIOS_DEMO = ["noticias.com", "tienda.com", "correo.com", "musica.com", "clima.com"]

# --------------------------- Pilas (listas) ------------------------
pila_atras = []
pila_adelante = []
pagina_actual = "inicio.com"
contador_demo = 0


# ------------------------------ Ventana -----------------------------
ventana = tk.Tk()
ventana.title("Pilas en acción — Historial de navegador")
ventana.geometry("980x600")
ventana.configure(bg=FONDO)

# --- Encabezado ---
tk.Label(ventana, text="Pilas en acción", font=FUENTE_TITULO,
          fg=TEXTO, bg=FONDO).pack(anchor="w", padx=26, pady=(20, 0))
tk.Label(ventana, text="Caso de estudio: historial de un navegador con dos pilas (Atrás / Adelante)",
          font=FUENTE_CHICA, fg=GRIS, bg=FONDO).pack(anchor="w", padx=26, pady=(0, 14))

# --- Barra de direccion ---
barra = tk.Frame(ventana, bg=PANEL, highlightthickness=1, highlightbackground="#2c3856")
barra.pack(fill="x", padx=26, pady=(0, 6))
interior = tk.Frame(barra, bg=PANEL)
interior.pack(fill="x", padx=14, pady=10)

btn_atras = tk.Button(interior, text="◀  Atrás", font=FUENTE_LABEL, bg=LILA, fg=TEXTO,
                       relief="flat", padx=14, pady=6, cursor="hand2")
btn_atras.pack(side="left", padx=(0, 8))

btn_adelante = tk.Button(interior, text="Adelante  ▶", font=FUENTE_LABEL, bg=ROJO, fg=TEXTO,
                          relief="flat", padx=14, pady=6, cursor="hand2")
btn_adelante.pack(side="left", padx=(0, 20))

pill = tk.Frame(interior, bg=FONDO, highlightthickness=1, highlightbackground="#2c3856")
pill.pack(side="left", fill="x", expand=True)
tk.Label(pill, text="🌐", bg=FONDO, fg=TEXTO, font=FUENTE_URL).pack(side="left", padx=(10, 4), pady=6)
lbl_url = tk.Label(pill, text=pagina_actual, bg=FONDO, fg=ACENTO, font=FUENTE_URL, anchor="w")
lbl_url.pack(side="left", fill="x", expand=True, pady=6)

entrada = tk.Entry(interior, font=FUENTE_ITEM, width=16, bg=FONDO, fg=TEXTO,
                    insertbackground=TEXTO, relief="flat")
entrada.pack(side="left", padx=(16, 6), ipady=6)

btn_ir = tk.Button(interior, text="Ir  →", font=FUENTE_LABEL, bg=ACENTO, fg=FONDO,
                    relief="flat", padx=14, pady=6, cursor="hand2")
btn_ir.pack(side="left")

# --- Cuerpo: pila atras | pagina actual | pila adelante ---
cuerpo = tk.Frame(ventana, bg=FONDO)
cuerpo.pack(fill="both", expand=True, padx=26, pady=10)
cuerpo.columnconfigure((0, 1, 2), weight=1, uniform="col")
cuerpo.rowconfigure(0, weight=1)


def panel_pila(titulo, color):
    marco = tk.Frame(cuerpo, bg=PANEL, highlightthickness=1, highlightbackground="#2c3856")
    cab = tk.Frame(marco, bg=PANEL)
    cab.pack(fill="x", padx=14, pady=(12, 4))
    tk.Label(cab, text="●", fg=color, bg=PANEL, font=FUENTE_LABEL).pack(side="left")
    tk.Label(cab, text=titulo, font=FUENTE_LABEL, fg=TEXTO, bg=PANEL).pack(side="left", padx=(6, 0))
    marco.contador = tk.Label(cab, text="(0)", font=FUENTE_CHICA, fg=GRIS, bg=PANEL)
    marco.contador.pack(side="right")
    tk.Label(marco, text="tope arriba ↑", font=FUENTE_CHICA, fg=GRIS, bg=PANEL).pack(anchor="w", padx=14)
    marco.lista = tk.Frame(marco, bg=PANEL)
    marco.lista.pack(fill="both", expand=True, padx=14, pady=(6, 14))
    return marco


panel_atras = panel_pila("Pila ATRÁS", LILA)
panel_atras.grid(row=0, column=0, sticky="nsew", padx=(0, 10))

panel_centro = tk.Frame(cuerpo, bg=TARJETA, highlightthickness=1, highlightbackground=ACENTO)
panel_centro.grid(row=0, column=1, sticky="nsew", padx=10)
tk.Label(panel_centro, text="PÁGINA ACTUAL", font=FUENTE_LABEL, fg=GRIS, bg=TARJETA).pack(pady=(28, 6))
lbl_pagina_grande = tk.Label(panel_centro, text=pagina_actual, font=("Georgia", 16, "bold"),
                              fg=TEXTO, bg=TARJETA, wraplength=200, justify="center")
lbl_pagina_grande.pack(pady=4, padx=10)
tk.Frame(panel_centro, bg="#2c3856", height=1).pack(fill="x", padx=20, pady=16)
lbl_resumen = tk.Label(panel_centro, text="", font=FUENTE_CHICA, fg=GRIS, bg=TARJETA)
lbl_resumen.pack()

panel_adelante = panel_pila("Pila ADELANTE", ROJO)
panel_adelante.grid(row=0, column=2, sticky="nsew", padx=(10, 0))

# --- Pie: mensaje de la ultima accion ---
pie = tk.Frame(ventana, bg=PANEL, highlightthickness=1, highlightbackground="#2c3856")
pie.pack(fill="x", padx=26, pady=(0, 20))
lbl_log = tk.Label(pie, text="Listo. Escribe un sitio y presiona 'Ir', o prueba Atrás / Adelante.",
                    font=FUENTE_CHICA, fg=TEXTO, bg=PANEL, anchor="w", justify="left", wraplength=900)
lbl_log.pack(anchor="w", padx=14, pady=8, fill="x")


# ------------------------------ Funciones ------------------------------
def dibujar_pila(panel, pila):
    """Redibuja las tarjetas de una pila, mostrando el tope resaltado."""
    for hijo in panel.lista.winfo_children():
        hijo.destroy()
    panel.contador.config(text=f"({len(pila)})")

    if not pila:
        tk.Label(panel.lista, text="— vacía —", font=FUENTE_CHICA, fg=GRIS, bg=PANEL).pack(pady=20)
        return

    for i, url in enumerate(reversed(pila)):       # tope primero
        es_tope = (i == 0)
        color = TOPE if es_tope else TARJETA
        letra = FONDO if es_tope else TEXTO
        texto = ("TOPE →  " if es_tope else "        ") + url
        tk.Label(panel.lista, text=texto, font=FUENTE_ITEM, bg=color, fg=letra,
                 anchor="w", padx=10, pady=6).pack(fill="x", pady=3)


def actualizar_pantalla(mensaje):
    lbl_url.config(text=pagina_actual)
    lbl_pagina_grande.config(text=pagina_actual)
    lbl_resumen.config(text=f"Atrás: {len(pila_atras)}    Adelante: {len(pila_adelante)}")
    lbl_log.config(text=mensaje)

    btn_atras.config(state="normal" if pila_atras else "disabled",
                      bg=LILA if pila_atras else "#2c3856")
    btn_adelante.config(state="normal" if pila_adelante else "disabled",
                         bg=ROJO if pila_adelante else "#2c3856")

    dibujar_pila(panel_atras, pila_atras)
    dibujar_pila(panel_adelante, pila_adelante)


def navegar(destino=None):
    global pagina_actual, contador_demo
    if destino is None:
        destino = entrada.get().strip()
        entrada.delete(0, "end")
    if not destino:
        destino = SITIOS_DEMO[contador_demo % len(SITIOS_DEMO)]
        contador_demo += 1

    pila_atras.append(pagina_actual)      # apilar pagina actual
    pila_adelante.clear()                 # se pierde el "adelante"
    pagina_actual = destino
    actualizar_pantalla(f"Navegaste a «{destino}»: se apiló la página anterior en ATRÁS.")


def ir_atras():
    global pagina_actual
    if not pila_atras:
        return
    pila_adelante.append(pagina_actual)   # apilar la que dejas
    pagina_actual = pila_atras.pop()      # desapilar el tope
    actualizar_pantalla(f"Retrocediste a «{pagina_actual}».")


def ir_adelante():
    global pagina_actual
    if not pila_adelante:
        return
    pila_atras.append(pagina_actual)      # apilar la que dejas
    pagina_actual = pila_adelante.pop()   # desapilar el tope
    actualizar_pantalla(f"Avanzaste a «{pagina_actual}».")


btn_ir.config(command=lambda: navegar())
btn_atras.config(command=ir_atras)
btn_adelante.config(command=ir_adelante)
entrada.bind("<Return>", lambda e: navegar())

actualizar_pantalla("Listo. Escribe un sitio y presiona 'Ir', o prueba Atrás / Adelante.")
ventana.mainloop()
