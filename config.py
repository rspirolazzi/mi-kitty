# ⚙️ Configuración de MiKitty

# 🖱️ CONFIGURACIÓN DEL MOUSE
MOUSE_INTERVAL = 60  # Segundos entre movimientos del mouse
MOUSE_MOVEMENT = 100  # Píxeles de movimiento (ida y vuelta)

# 👀 CONFIGURACIÓN DE TEAMS
TEAMS_CHECK_INTERVAL = 5  # Segundos entre verificaciones de Teams
TEAMS_NOTIFICATION_COOLDOWN = 10  # Segundos entre notificaciones para evitar spam

# 🔊 CONFIGURACIÓN DE NOTIFICACIONES
ENABLE_SOUND = True  # Reproducir sonido cuando se detecte notificación
ENABLE_LOG = True    # Guardar log de notificaciones
ENABLE_FLASH = False # Parpadear pantalla (experimental)

# 🎨 CONFIGURACIÓN DE DETECCIÓN VISUAL
# Rangos de color para detección de badge rojo (HSV)
RED_LOWER_1 = [0, 120, 70]
RED_UPPER_1 = [10, 255, 255]
RED_LOWER_2 = [170, 120, 70]
RED_UPPER_2 = [180, 255, 255]

# Configuración de área de búsqueda de notificaciones
NOTIFICATION_AREA_TOP = 0.0    # Porcentaje desde arriba (0.0 = 0%)
NOTIFICATION_AREA_LEFT = 0.7   # Porcentaje desde izquierda (0.7 = 70%)
NOTIFICATION_AREA_HEIGHT = 0.3 # Altura del área (0.3 = 30% de pantalla)
NOTIFICATION_AREA_WIDTH = 0.3  # Ancho del área (0.3 = 30% de pantalla)

# 🔧 CONFIGURACIÓN AVANZADA
DEBUG_MODE = False       # Mostrar información de debug
SAVE_SCREENSHOTS = False # Guardar capturas para debug
MAX_LOG_SIZE = 1000      # Máximo número de líneas en el log