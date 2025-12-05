# 🐱 MiKitty - Detector de Inactividad (Asíncrono)

## 📋 Descripción
Este proyecto combina dos funcionalidades ejecutándose **en paralelo**:
1. **Mantener el equipo activo** moviendo el mouse automáticamente (cada X segundos)
2. **Evitar que aplicaciones como Microsoft Teams marquen el estado como ausente** usando visión artificial (cada Y segundos)

### ✨ **Nuevo: Ejecución Asíncrona**
- � **Hilos independientes**: Mouse y Teams funcionan por separado
- ⚙️ **Intervalos configurables**: Personaliza cada tarea independientemente  
- �🚀 **Mayor eficiencia**: No bloquea una tarea mientras ejecuta la otra
- 🎛️ **Control granular**: Configura cada funcionalidad según tus necesidades

## 🚀 Instalación

### 1. Instalar dependencias
```powershell
pip install -r requirements.txt
```

### 2. Si hay problemas con PyAudio en Windows:
```powershell
pip install pipwin
pipwin install pyaudio
```

## 📁 Archivos del proyecto

- **`main.py`** - Script principal limpio que coordina ambas funcionalidades
- **`mouse_keeper.py`** - 🆕 Módulo independiente para mantener el equipo activo
- **`teams_detector.py`** - Módulo independiente para evitar estado ausente en Teams
- **`config.py`** - Archivo de configuración centralizada
- **`ejemplos.py`** - Diferentes configuraciones y ejemplos de uso
- **`teams_audio_detector.py`** - Detector de audio de notificaciones de Teams (experimental)
- **`requirements.txt`** - Dependencias del proyecto

### ✨ **Nueva Arquitectura Modular:**
- 🧩 **Componentes separados**: Cada funcionalidad en su propio archivo
- 🔄 **Reutilizable**: Usa `MouseKeepAlive` o `TeamsDetector` independientemente
- 🧹 **Código limpio**: `main.py` es ahora más simple y legible
- 🔧 **Fácil mantenimiento**: Modifica un componente sin afectar otros

## 🎯 Cómo usar

### Opción 1: Configuración por defecto
```powershell
python main.py
```
- 🖱️ Mouse cada 60 segundos
- 👀 Teams cada 5 segundos

### Opción 2: Ejemplos interactivos
```powershell
python ejemplos.py
```
Incluye configuraciones predefinidas:
- ⚡ **Rápida**: Mouse/30s, Teams/3s
- 🐌 **Lenta**: Mouse/120s, Teams/10s  
- ⚖️ **Equilibrada**: Mouse/60s, Teams/5s
- 👀 **Solo Teams**: Solo monitoreo
- 🖱️ **Solo Mouse**: Solo mantener activo
- 🛠️ **Personalizada**: Tú eliges los intervalos

### Opción 3: Configuración programática
```python
from main import MiKitty

# Crear instancia con intervalos personalizados
mikitty = MiKitty(
    mouse_interval=45,      # Mouse cada 45 segundos
    teams_check_interval=3  # Teams cada 3 segundos
)

# Iniciar ambos hilos
mikitty.start()
```

### Opción 4: Uso de componentes individuales
```python
# Solo mantener equipo activo
from mouse_keeper import MouseKeepAlive

mouse_keeper = MouseKeepAlive(interval=30)
mouse_keeper.start()
# ... hacer otras cosas ...
mouse_keeper.stop()

# Solo evitar estado ausente en Teams
from teams_detector import TeamsDetector

teams_detector = TeamsDetector()
if teams_detector.check_teams_notifications():
    print("¡Notificación detectada!")
```

## ⚙️ Configuración

### Ajustar sensibilidad del detector visual
En `teams_detector.py`, modifica estos parámetros:

```python
# Tiempo entre notificaciones (segundos)
self.notification_cooldown = 10

# Rango de colores para detección
lower_red1 = np.array([0, 120, 70])   # Rojo más oscuro
upper_red1 = np.array([10, 255, 255]) # Rojo más claro
```

### Ajustar frecuencia de verificación
En `main.py`, cambia el intervalo:

```python
time.sleep(60)  # Verificar cada 60 segundos
```

## 🔧 Personalización

### Acciones cuando se detecta una notificación
En `main.py`, en la sección de detección, puedes agregar:

```python
if teams_detector.check_teams_notifications():
    print("🔔 ¡NUEVA NOTIFICACIÓN DE TEAMS!")
    
    # 🔊 Reproducir sonido personalizado
    # import pygame
    # pygame.mixer.init()
    # pygame.mixer.music.load("notification.mp3")
    # pygame.mixer.music.play()
    
    # 📧 Enviar email
    # send_email("Nueva notificación de Teams!")
    
    # 📱 Notificación push al móvil
    # send_push_notification("Teams", "Nuevo mensaje")
    
    # 💡 Cambiar color de LED/smart bulb
    # control_smart_bulb(color="red")
```

## 🎨 Métodos de detección

### 1. Detección Visual
- **Ventajas**: Más confiable, no depende del audio
- **Desventajas**: Consume más CPU, requiere pantalla visible

### 2. Detección de Audio
- **Ventajas**: Funciona en background, bajo consumo
- **Desventajas**: Puede dar falsos positivos, requiere audio activado

### 3. Detección de Ventanas
- **Ventajas**: Muy rápido, bajo consumo
- **Desventajas**: Solo funciona si Teams está abierto en escritorio

## 🐛 Solución de problemas

### "No se detectan notificaciones"
1. Verifica que Teams esté abierto
2. Asegúrate de que las notificaciones estén activadas en Teams
3. Prueba enviándote un mensaje a ti mismo
4. Ejecuta `teams_detector.py` individualmente para debug

### "Error con OpenCV/PyAudio"
```powershell
# Reinstalar dependencias
pip uninstall opencv-python pyaudio
pip install opencv-python
pip install pyaudio
```

### "Falsos positivos"
1. Ajusta los rangos de color en `detect_notification_badge()`
2. Modifica el `notification_cooldown` para reducir frecuencia
3. Ajusta el área de búsqueda de notificaciones

## 📊 Debug y pruebas

### Guardar capturas de pantalla para debug
```python
detector = TeamsDetector()
detector.save_debug_screenshot()  # Guarda captura con timestamp
```

### Ver qué está detectando
Ejecuta `teams_detector.py` para ver output detallado:
```
🔍 Probando detector de Teams...
📱 Monitoreando Teams... 14:30:15
🔔 NOTIFICACIÓN DE TEAMS DETECTADA! 14:30:45
  - Badge rojo: ✅
  - Ventana con mensajes: ❌  
  - Popup de notificación: ❌
```

## 🚨 Notas importantes

- **Privacidad**: El script solo analiza colores y formas, no lee contenido
- **Rendimiento**: El detector visual usa ~5-10% CPU adicional
- **Compatibilidad**: Probado en Windows 10/11 con Teams desktop
- **Permisos**: Requiere permisos para capturar pantalla y controlar mouse

## 🤝 Contribuciones

¡Las mejoras son bienvenidas! Ideas para contribuir:
- Soporte para Teams en navegador web
- Detección de diferentes tipos de notificaciones
- Interfaz gráfica de configuración
- Soporte para múltiples monitores
- Integración con otras aplicaciones

---
*🐱 MiKitty - Mantente conectado y siempre activo*

# MiKitty

MiKitty es una herramienta para mantener tu computadora activa simulando movimiento del mouse y, además, te alegra el día mostrando chistes aleatorios en la consola cada vez que se mueve el mouse.

## ¿Para qué sirve?
- Mueve el mouse automáticamente cada cierto intervalo de tiempo para evitar que tu equipo entre en modo inactivo o sleep.
- Simula clics suaves y restaura la posición original del mouse.
- Por cada movimiento, busca un chiste aleatorio en internet y lo muestra en la consola. Si no hay conexión, te avisa.
- Ayuda a que aplicaciones como Microsoft Teams no te pongan en estado "ausente".
- Incluye animación ASCII de un mouse (opcional y comentada en el código).

## Instalación
1. Clona este repositorio o descarga los archivos.
2. Instala las dependencias:
   ```bash
   pip install -r requirements.txt
   ```
3. Ejecuta el programa principal:
   ```bash
   python main.py
   ```

## Requisitos
- Python 3.8 o superior
- Paquetes: `pyautogui`, `requests`

## Créditos
- Chistes obtenidos de [JokeAPI](https://jokeapi.dev/)

## ASCII Gatito

```
      /\_/\
     ( o.o )
      > ^ <
```

¡Disfruta MiKitty y que nunca te falte un buen chiste mientras trabajas! 😸