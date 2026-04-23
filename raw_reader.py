import matplotlib.pyplot as plt
import numpy as np
import ltspice

# 1. Cargar el archivo RAW generado por LTspice
filepath = 'filtro.raw'
l = ltspice.Ltspice(filepath)
l.parse()

# 2. Extraer los datos
# En nuestro netlist, el nodo de salida se llama 'OUT'
frecuencia = l.get_frequency()
# Obtenemos el voltaje en el nodo OUT. LTspice lo guarda como un número complejo (magnitud y fase)
V_out = l.get_data('V(out)')

# 3. Convertir la magnitud a Decibelios (dB)
# Abs() obtiene la magnitud del número complejo
magnitud_dB = 20 * np.log10(np.abs(V_out))

# 4. Graficar los resultados (Diagrama de Bode de Magnitud)
plt.figure(figsize=(10, 5))
plt.semilogx(frecuencia, magnitud_dB)
plt.title('Respuesta en Frecuencia (Simulación de LTspice)')
plt.xlabel('Frecuencia (Hz)')
plt.ylabel('Amplitud (dB)')
plt.axvline(100, color='green', linestyle='--', label='Corte Teórico: 100 Hz')
plt.grid(which='both', axis='both')
plt.legend()
plt.show()