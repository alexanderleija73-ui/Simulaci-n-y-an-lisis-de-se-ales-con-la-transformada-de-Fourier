"""
=============================================================================
ANÁLISIS DE SEÑALES EN EL DOMINIO DEL TIEMPO Y LA FRECUENCIA
Transformada de Fourier - Actividad de Señales y Sistemas
=============================================================================
Autor: [Tu nombre]
Fecha: 2026

Descripción:
    Este script implementa el análisis de señales elementales usando la
    Transformada de Fourier Discreta (DFT) con NumPy. Se generan y analizan:
      - Pulso rectangular
      - Función escalón (Heaviside)
      - Función senoidal
    Para cada señal se grafica su representación temporal y espectro de
    frecuencia (magnitud y fase). Además, se verifican propiedades de la
    Transformada de Fourier: linealidad, desplazamiento en el tiempo y
    escalamiento en frecuencia.

Librerías requeridas:
    pip install numpy scipy matplotlib
=============================================================================
"""

import numpy as np
import matplotlib.pyplot as plt
import matplotlib.gridspec as gridspec

# ─────────────────────────────────────────────────────────────────────────────
# PARÁMETROS GLOBALES
# ─────────────────────────────────────────────────────────────────────────────
Fs = 1000          # Frecuencia de muestreo (Hz)
T  = 1.0           # Duración total de la señal (segundos)
N  = int(Fs * T)   # Número de muestras totales
t  = np.linspace(0, T, N, endpoint=False)   # Vector de tiempo
f  = np.fft.fftfreq(N, d=1/Fs)             # Vector de frecuencias (Hz)

# Colores para las gráficas
COLOR_SIGNAL = "#2563EB"   # Azul
COLOR_MAG    = "#DC2626"   # Rojo
COLOR_PHASE  = "#16A34A"   # Verde


# ─────────────────────────────────────────────────────────────────────────────
# FUNCIÓN AUXILIAR: calcular y graficar TF de una señal
# ─────────────────────────────────────────────────────────────────────────────
def calcular_espectro(signal):
    """
    Calcula la Transformada de Fourier Discreta de una señal.

    Parámetros:
        signal (ndarray): Señal en el dominio del tiempo.

    Retorna:
        fft_vals  (ndarray): Valores complejos de la TF.
        magnitud  (ndarray): Magnitud del espectro (normalizada).
        fase      (ndarray): Fase del espectro en radianes.
        f_shift   (ndarray): Frecuencias centradas en 0 (Hz).
        mag_shift (ndarray): Magnitud centrada en 0.
        phase_shift(ndarray): Fase centrada en 0.
    """
    fft_vals   = np.fft.fft(signal)
    magnitud   = np.abs(fft_vals) / N          # Normalización por N muestras
    fase       = np.angle(fft_vals)

    # fftshift centra el espectro alrededor de frecuencia 0
    f_shift    = np.fft.fftshift(f)
    mag_shift  = np.fft.fftshift(magnitud)
    phase_shift= np.fft.fftshift(fase)

    return fft_vals, magnitud, fase, f_shift, mag_shift, phase_shift


def graficar_senal(t, signal, f_shift, mag_shift, phase_shift,
                   nombre, color=COLOR_SIGNAL, xlim_freq=(-100, 100)):
    """
    Genera una figura con tres subplots:
      1. Señal en el dominio del tiempo.
      2. Magnitud del espectro de frecuencia.
      3. Fase del espectro de frecuencia.

    Parámetros:
        t, signal       : Vector tiempo y señal.
        f_shift         : Frecuencias centradas.
        mag_shift       : Magnitud centrada.
        phase_shift     : Fase centrada.
        nombre          : Título de la señal.
        color           : Color de la línea temporal.
        xlim_freq       : Rango visible del eje de frecuencias.
    """
    fig, axes = plt.subplots(3, 1, figsize=(10, 8))
    fig.suptitle(nombre, fontsize=14, fontweight="bold")

    # --- Dominio del tiempo ---
    axes[0].plot(t, signal, color=color, linewidth=1.5)
    axes[0].set_title("Dominio del Tiempo")
    axes[0].set_xlabel("Tiempo (s)")
    axes[0].set_ylabel("Amplitud")
    axes[0].grid(True, alpha=0.3)
    axes[0].set_xlim([t[0], t[-1]])

    # --- Magnitud del espectro ---
    axes[1].plot(f_shift, mag_shift, color=COLOR_MAG, linewidth=1.5)
    axes[1].set_title("Espectro de Frecuencia — Magnitud")
    axes[1].set_xlabel("Frecuencia (Hz)")
    axes[1].set_ylabel("|X(f)| (normalizada)")
    axes[1].set_xlim(xlim_freq)
    axes[1].grid(True, alpha=0.3)

    # --- Fase del espectro ---
    axes[2].plot(f_shift, phase_shift, color=COLOR_PHASE, linewidth=1.0)
    axes[2].set_title("Espectro de Frecuencia — Fase")
    axes[2].set_xlabel("Frecuencia (Hz)")
    axes[2].set_ylabel("Fase (rad)")
    axes[2].set_xlim(xlim_freq)
    axes[2].grid(True, alpha=0.3)

    plt.tight_layout()
    return fig


# =============================================================================
# SECCIÓN 1: PULSO RECTANGULAR
# =============================================================================
print("=" * 60)
print("SECCIÓN 1: Pulso Rectangular")
print("=" * 60)

# Definición del pulso: vale 1 entre t=0.4 s y t=0.6 s
t_inicio = 0.4
t_fin    = 0.6
pulso_rect = np.where((t >= t_inicio) & (t < t_fin), 1.0, 0.0)

# Cálculo de la Transformada de Fourier
_, _, _, f_shift, mag_rect, phase_rect = calcular_espectro(pulso_rect)

# Visualización
fig1 = graficar_senal(t, pulso_rect, f_shift, mag_rect, phase_rect,
                      "Señal 1: Pulso Rectangular\n"
                      "rect(t): 1 para 0.4 ≤ t < 0.6, 0 en otro caso",
                      xlim_freq=(-50, 50))
fig1.savefig("pulso_rectangular.png", dpi=150, bbox_inches="tight")
print("  ✔ Espectro calculado. Archivo guardado: pulso_rectangular.png")

# Nota teórica:
# La TF de un pulso rectangular es una función sinc: X(f) = A·τ·sinc(f·τ)
# donde τ es el ancho del pulso. Los ceros del sinc ocurren en f = n/τ.
ancho = t_fin - t_inicio
print(f"  Ancho del pulso τ = {ancho} s → zeros teóricos en f = ±{1/ancho:.1f}, ±{2/ancho:.1f}, ±{3/ancho:.1f} Hz")


# =============================================================================
# SECCIÓN 2: FUNCIÓN ESCALÓN (HEAVISIDE)
# =============================================================================
print("\n" + "=" * 60)
print("SECCIÓN 2: Función Escalón")
print("=" * 60)

# La función escalón sube a 1 en t = 0.5 s
t0_escalon   = 0.5
escalon      = np.where(t >= t0_escalon, 1.0, 0.0)

_, _, _, _, mag_escalon, phase_escalon = calcular_espectro(escalon)

fig2 = graficar_senal(t, escalon, f_shift, mag_escalon, phase_escalon,
                      "Señal 2: Función Escalón Unitario\n"
                      "u(t): 0 para t < 0.5, 1 para t ≥ 0.5",
                      xlim_freq=(-50, 50))
fig2.savefig("escalon.png", dpi=150, bbox_inches="tight")
print("  ✔ Espectro calculado. Archivo guardado: escalon.png")
print("  Nota: El escalón tiene energía concentrada en bajas frecuencias.")


# =============================================================================
# SECCIÓN 3: FUNCIÓN SENOIDAL
# =============================================================================
print("\n" + "=" * 60)
print("SECCIÓN 3: Función Senoidal")
print("=" * 60)

# Senoidal: x(t) = A·sin(2π·f0·t)
f0       = 50     # Frecuencia fundamental en Hz
A_seno   = 1.0    # Amplitud
senoidal = A_seno * np.sin(2 * np.pi * f0 * t)

_, _, _, _, mag_seno, phase_seno = calcular_espectro(senoidal)

fig3 = graficar_senal(t, senoidal, f_shift, mag_seno, phase_seno,
                      f"Señal 3: Función Senoidal\n"
                      f"x(t) = {A_seno}·sin(2π·{f0}·t)",
                      xlim_freq=(-150, 150))
fig3.savefig("senoidal.png", dpi=150, bbox_inches="tight")
print(f"  ✔ Frecuencia f0 = {f0} Hz → picos esperados en ±{f0} Hz")
print(f"  Archivo guardado: senoidal.png")


# =============================================================================
# SECCIÓN 4: PROPIEDADES DE LA TRANSFORMADA DE FOURIER
# =============================================================================
print("\n" + "=" * 60)
print("SECCIÓN 4: Propiedades de la Transformada de Fourier")
print("=" * 60)

# ─── 4.1 LINEALIDAD: TF(a·x1 + b·x2) = a·TF(x1) + b·TF(x2) ───────────────
print("\n  4.1 Propiedad de Linealidad")
a, b    = 2.0, 0.5          # Coeficientes
f1_hz   = 30                # Frecuencia señal 1
f2_hz   = 80                # Frecuencia señal 2

x1      = np.sin(2 * np.pi * f1_hz * t)
x2      = np.sin(2 * np.pi * f2_hz * t)
combinada = a * x1 + b * x2  # Combinación lineal en tiempo

# TF de la combinación y comparación con la combinación de TFs
fft_x1, _, _, _, mag_x1, _  = calcular_espectro(x1)
fft_x2, _, _, _, mag_x2, _  = calcular_espectro(x2)
fft_comb, _, _, _, mag_comb, _ = calcular_espectro(combinada)

fft_lineal  = a * fft_x1 + b * fft_x2        # TF combinada linealmente
mag_lineal  = np.abs(np.fft.fftshift(fft_lineal)) / N

error_linealidad = np.max(np.abs(mag_comb - mag_lineal))
print(f"  Error máximo (linealidad): {error_linealidad:.2e}  ← ~0 confirma la propiedad")

fig4, axes4 = plt.subplots(2, 1, figsize=(10, 6))
fig4.suptitle("Propiedad de Linealidad\n"
              f"TF(2·sin({f1_hz}Hz) + 0.5·sin({f2_hz}Hz))", fontweight="bold")
axes4[0].plot(t, combinada, color=COLOR_SIGNAL, linewidth=1.2)
axes4[0].set(title="Señal combinada en tiempo", xlabel="Tiempo (s)", ylabel="Amplitud")
axes4[0].grid(True, alpha=0.3)

axes4[1].plot(f_shift, mag_comb,   color=COLOR_MAG,   lw=2.0, label="TF(combinada)", zorder=3)
axes4[1].plot(f_shift, mag_lineal, color="#F59E0B", lw=1.2,
              linestyle="--", label="a·TF(x1) + b·TF(x2)", zorder=2)
axes4[1].set(title="Espectros (deben superponerse)", xlabel="Frecuencia (Hz)",
             ylabel="|X(f)|", xlim=(-150, 150))
axes4[1].legend(); axes4[1].grid(True, alpha=0.3)
plt.tight_layout()
fig4.savefig("propiedad_linealidad.png", dpi=150, bbox_inches="tight")

# ─── 4.2 DESPLAZAMIENTO EN EL TIEMPO ─────────────────────────────────────────
# Si x(t) → X(f), entonces x(t-t0) → X(f)·e^(-j2π·f·t0)
# El desplazamiento en tiempo sólo afecta la FASE, no la magnitud.
print("\n  4.2 Propiedad de Desplazamiento en el Tiempo")
t0_desp     = 0.1           # Desplazamiento en segundos
muestras_desp = int(t0_desp * Fs)

# Señal original y señal desplazada (roll circular)
x_orig      = pulso_rect.copy()
x_desp      = np.roll(pulso_rect, muestras_desp)

_, _, _, _, mag_orig, phase_orig = calcular_espectro(x_orig)
_, _, _, _, mag_desp, phase_desp = calcular_espectro(x_desp)

error_mag_desp = np.max(np.abs(mag_orig - mag_desp))
print(f"  Desplazamiento t0 = {t0_desp} s ({muestras_desp} muestras)")
print(f"  Diferencia máxima en magnitud: {error_mag_desp:.2e}  ← ~0 confirma que la magnitud NO cambia")

fig5, axes5 = plt.subplots(2, 2, figsize=(12, 7))
fig5.suptitle("Propiedad de Desplazamiento en el Tiempo\n"
              f"x(t−{t0_desp}s): la magnitud se conserva, la fase cambia", fontweight="bold")
axes5[0,0].plot(t, x_orig, color=COLOR_SIGNAL, lw=1.5)
axes5[0,0].set(title="x(t) — Original", xlabel="Tiempo (s)"); axes5[0,0].grid(True, alpha=0.3)
axes5[0,1].plot(t, x_desp, color="#7C3AED", lw=1.5)
axes5[0,1].set(title=f"x(t−{t0_desp}s) — Desplazada", xlabel="Tiempo (s)"); axes5[0,1].grid(True, alpha=0.3)
axes5[1,0].plot(f_shift, mag_orig, color=COLOR_MAG, lw=1.5)
axes5[1,0].set(title="|X(f)| Original", xlabel="Hz", xlim=(-50,50)); axes5[1,0].grid(True, alpha=0.3)
axes5[1,1].plot(f_shift, mag_desp, color=COLOR_MAG, lw=1.5, linestyle="--")
axes5[1,1].set(title="|X(f)| Desplazada (igual magnitud)", xlabel="Hz", xlim=(-50,50))
axes5[1,1].grid(True, alpha=0.3)
plt.tight_layout()
fig5.savefig("propiedad_desplazamiento.png", dpi=150, bbox_inches="tight")

# ─── 4.3 ESCALAMIENTO EN FRECUENCIA ──────────────────────────────────────────
# Comprimir señal en tiempo → expansión en frecuencia (y viceversa)
print("\n  4.3 Propiedad de Escalamiento en Frecuencia")
f_base   = 30    # Hz
f_doble  = 60    # Hz — compresión temporal equivale a multiplicar frecuencia

x_base   = np.sin(2 * np.pi * f_base  * t)
x_doble  = np.sin(2 * np.pi * f_doble * t)   # "comprimida" al doble de velocidad

_, _, _, _, mag_base,  _ = calcular_espectro(x_base)
_, _, _, _, mag_doble, _ = calcular_espectro(x_doble)

fig6, axes6 = plt.subplots(2, 2, figsize=(12, 7))
fig6.suptitle("Propiedad de Escalamiento en Frecuencia\n"
              "Al comprimir la señal en el tiempo, el espectro se expande", fontweight="bold")
axes6[0,0].plot(t[:200], x_base[:200],  color=COLOR_SIGNAL, lw=1.5)
axes6[0,0].set(title=f"x(t): {f_base} Hz", xlabel="Tiempo (s)"); axes6[0,0].grid(True, alpha=0.3)
axes6[0,1].plot(t[:200], x_doble[:200], color="#7C3AED", lw=1.5)
axes6[0,1].set(title=f"x(2t): {f_doble} Hz", xlabel="Tiempo (s)"); axes6[0,1].grid(True, alpha=0.3)
axes6[1,0].plot(f_shift, mag_base,  color=COLOR_MAG, lw=1.5)
axes6[1,0].set(title=f"|X(f)| pico en {f_base} Hz", xlabel="Hz", xlim=(-150,150))
axes6[1,0].grid(True, alpha=0.3)
axes6[1,1].plot(f_shift, mag_doble, color=COLOR_MAG, lw=1.5, linestyle="--")
axes6[1,1].set(title=f"|X(f)| pico en {f_doble} Hz", xlabel="Hz", xlim=(-150,150))
axes6[1,1].grid(True, alpha=0.3)
plt.tight_layout()
fig6.savefig("propiedad_escalamiento.png", dpi=150, bbox_inches="tight")

print("\n  Archivos guardados: propiedad_linealidad.png, "
      "propiedad_desplazamiento.png, propiedad_escalamiento.png")


# =============================================================================
# SECCIÓN 5: RESUMEN EN CONSOLA
# =============================================================================
print("\n" + "=" * 60)
print("RESUMEN DE RESULTADOS")
print("=" * 60)
print("""
Señales analizadas:
  1. Pulso rectangular  → Espectro tipo sinc; ceros en f = n/τ
  2. Función escalón    → Energía concentrada en bajas frecuencias
  3. Senoidal (50 Hz)   → Dos impulsos espectrales en ±50 Hz

Propiedades verificadas:
  ✔ Linealidad  : TF(a·x1 + b·x2) = a·TF(x1) + b·TF(x2)
  ✔ Desplazamiento temporal : |TF(x(t−t0))| = |TF(x(t))|
  ✔ Escalamiento frecuencial: comprimir en tiempo expande en frecuencia

Archivos generados:
  • pulso_rectangular.png
  • escalon.png
  • senoidal.png
  • propiedad_linealidad.png
  • propiedad_desplazamiento.png
  • propiedad_escalamiento.png
""")

# Mostrar todas las figuras (útil en entorno interactivo / Jupyter)
plt.show()
