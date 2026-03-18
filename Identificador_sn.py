import tkinter as tk
from openpyxl import load_workbook, Workbook
from datetime import datetime
import os
import ttkbootstrap as ttk  # Interface moderna


# --------------------
# Funções de Log
# --------------------

def obter_caminho_log():
    data_formatada = datetime.now().strftime("%d.%m.%Y")
    pasta = data_formatada
    arquivo = f"{data_formatada}.xlsx"

    if not os.path.exists(pasta):
        os.makedirs(pasta)

    return os.path.join(pasta, arquivo)


def salvar_log(serial):
    caminho_arquivo = obter_caminho_log()
    data_atual = datetime.now().strftime("%d/%m/%Y %H:%M:%S")

    if os.path.exists(caminho_arquivo):
        wb = load_workbook(caminho_arquivo)
        ws = wb.active
    else:
        wb = Workbook()
        ws = wb.active
        ws.append(["Data", "Serial"])

    ws.append([data_atual, serial])
    wb.save(caminho_arquivo)


# --------------------
# Verificação de Modelo
# --------------------

def verificar_modelo():
    serial = entry_serial.get().strip()

    if not serial:
        label_resultado.config(text="Digite o SERIAL.", bootstyle="danger")
        return False

    # Identificação moderna
    if "0000YML" in serial:
        modelo = "X3357 ATL - AEB17A1"
        estilo = "warning"
    elif "0000Y73" in serial:
        modelo = "X3357 COS - AEB17B1"
        estilo = "warning"
    elif "0000KMQ" in serial:
        modelo = "X2821 ATL - AEB16A1"
        estilo = "primary"
    elif "0000KMJ" in serial:
        modelo = "X2821 COS - AEB16B1"
        estilo = "primary"
    elif "000019G" in serial:
        modelo = "X2835 ATL - AEB15A1"
        estilo = "secondary"
    elif "00001AN" in serial:
        modelo = "X2835 LGES - AEB15B1"
        estilo = "secondary"
    elif "0000HUT" in serial:
        modelo = "X3359 ATL - AEB18A1"
        estilo = "success"
    elif "0000Q1F" in serial:
        modelo = "X3359 LGES - AEB18B1"
        estilo = "success"        
    else:
        modelo = "Modelo não identificado."
        estilo = "danger"

    label_resultado.config(text=modelo, bootstyle=estilo)
    salvar_log(serial)
    return True


def limpar_campos():
    entry_serial.delete(0, tk.END)
    label_resultado.config(text="")
    entry_serial.focus_set()


def processar_serial(event=None):
    if verificar_modelo():
        root.after(4000, limpar_campos)
    else:
        entry_serial.focus_set()


# --------------------
# INTERFACE (Layout 2025)
# --------------------

root = ttk.Window(themename="litera")
root.title("Salcomp SN Check")
root.geometry("500x360")
root.resizable(False, False)

# --- TÍTULO ---
titulo = ttk.Label(
    root,
    text="Salcomp SN Check",
    font=("Segoe UI", 26, "bold"),
    bootstyle="primary"
)
titulo.pack(pady=20)

# --- CARD CENTRAL ---
card = ttk.Frame(root, padding=20, bootstyle="secondary")
card.pack(fill="x", padx=25, pady=10)

# Campo Serial
ttk.Label(card, text="Digite o Serial:", font=("Segoe UI", 12)).pack(anchor="w", pady=(0, 5))
entry_serial = ttk.Entry(card, font=("Segoe UI", 13), width=45)
entry_serial.pack(fill="x", pady=(0, 5))

# Enter aciona a verificação
entry_serial.bind("<Return>", processar_serial)

# Resultado
label_resultado = ttk.Label(
    root,
    text="",
    font=("Segoe UI", 18, "bold"),
    anchor="center"
)
label_resultado.pack(pady=25)

entry_serial.focus_set()

root.mainloop()
