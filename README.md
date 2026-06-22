📡 Análisis de Señales con la Transformada de Fourier

> Actividad de Señales y Sistemas — Análisis en el dominio del tiempo y la frecuencia usando Python.

---

## 📋 Descripción

Este repositorio contiene el código Python para analizar señales elementales mediante la **Transformada Discreta de Fourier (DFT)**. Se generan tres señales base, se visualizan en el dominio del tiempo y del espectro, y se verifican tres propiedades fundamentales de la Transformada de Fourier.

---

## 🎯 Objetivos

- Representar señales en el dominio del tiempo.
- Calcular y visualizar el espectro de frecuencia (magnitud y fase) con `np.fft.fft()`.
- Verificar experimentalmente propiedades de la Transformada de Fourier.
- Comparar cómo las señales lucen diferente en cada dominio.

---

## 📁 Estructura del repositorio

```
fourier-analysis/
│
├── fourier_analysis.py     # Script principal con todo el análisis
├── README.md               # Este archivo
│
└── imagenes/               # Gráficas generadas al ejecutar el script
    ├── pulso_rectangular.png
    ├── escalon.png
    ├── senoidal.png
    ├── propiedad_linealidad.png
    ├── propiedad_desplazamiento.png
    └── propiedad_escalamiento.png
```

---

## 🧪 Señales analizadas

| Señal | Definición | Espectro esperado |
|---|---|---|
| **Pulso rectangular** | `rect(t)`: 1 para `0.4 ≤ t < 0.6` | Función **sinc** centrada en f=0 |
| **Función escalón** | `u(t)`: 0 antes de `t=0.5`, 1 después | Energía concentrada en **baja frecuencia** |
| **Senoidal** | `sin(2π·50·t)` | Dos **impulsos** en ±50 Hz |

---

## ⚙️ Propiedades verificadas

### 1. Linealidad
```
TF(a·x₁(t) + b·x₂(t)) = a·TF(x₁) + b·TF(x₂)
```
Se combinan dos senoidales con distintos coeficientes y se comprueba que la TF de la suma coincide con la suma ponderada de las TFs individuales.

### 2. Desplazamiento en el tiempo
```
x(t − t₀)  →  X(f)·e^(−j2π·f·t₀)
```
Al desplazar un pulso rectangular en el tiempo, su **magnitud espectral no cambia**; sólo varía la fase.

### 3. Escalamiento en frecuencia
```
x(a·t)  →  (1/|a|)·X(f/a)
```
Al comprimir la señal en el tiempo (aumentar la frecuencia del seno de 30 Hz a 60 Hz), el espectro se **expande** hacia frecuencias más altas.

---

## 🚀 Instalación y uso

### 1. Clonar el repositorio
```bash
git clone https://github.com/TU_USUARIO/fourier-analysis.git
cd fourier-analysis
```

### 2. Instalar dependencias
```bash
pip install numpy matplotlib scipy
```

### 3. Ejecutar el script
```bash
python fourier_analysis.py
```

Las imágenes se generan automáticamente en el directorio actual. En un entorno interactivo (Jupyter, VS Code, Spyder) también se muestran las ventanas de gráficas.

### ▶️ Ejecución rápida en Google Colab
[![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/)

Sube el archivo `fourier_analysis.py` y ejecuta:
```python
exec(open("fourier_analysis.py").read())
```

---

## 📊 Resultados esperados

Cada señal produce una figura con tres paneles:

```
┌────────────────────────────────────────┐
│  Panel 1: Señal en el tiempo           │
│  Panel 2: Magnitud del espectro |X(f)| │
│  Panel 3: Fase del espectro ∠X(f)      │
└────────────────────────────────────────┘
```

---

## 📚 Conceptos clave

- **Transformada de Fourier (TF):** Descompone una señal en sus componentes de frecuencia.
- **DFT / FFT:** Versión discreta y algoritmo eficiente de la TF.
- **Espectro de magnitud:** ¿Cuánto de cada frecuencia hay en la señal?
- **Espectro de fase:** ¿Cómo están desfasadas las componentes?
- **Función sinc:** Espectro teórico del pulso rectangular.

---

## 🛠️ Tecnologías

| Herramienta | Versión recomendada | Uso |
|---|---|---|
| Python | 3.9+ | Lenguaje base |
| NumPy | 1.24+ | Cálculo de la FFT y arreglos |
| Matplotlib | 3.7+ | Visualización de señales |
| SciPy | 1.10+ | Funciones adicionales de señales |

---

## 👤 Autor

**[Tu nombre completo]**
- Matrícula: [Tu matrícula]
- Curso: Señales y Sistemas
- Institución: [Tu institución]

---

## 📄 Licencia

MIT License — libre para uso académico.
