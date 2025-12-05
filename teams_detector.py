import pyautogui
import cv2
import numpy as np
import time
from PIL import Image, ImageFilter
import os
try:
    from config import *
except ImportError:
    # Valores por defecto si no existe config.py
    TEAMS_NOTIFICATION_COOLDOWN = 10
    DEBUG_MODE = False
    SAVE_SCREENSHOTS = False

class TeamsDetector:
    def __init__(self):
        self.last_notification_time = 0
        self.notification_cooldown = TEAMS_NOTIFICATION_COOLDOWN
        
    def capture_screen(self):
        """Captura toda la pantalla"""
        screenshot = pyautogui.screenshot()
        return cv2.cvtColor(np.array(screenshot), cv2.COLOR_RGB2BGR)
        
    def find_teams_taskbar_icon(self, screenshot):
        """Busca el ícono de Teams en la barra de tareas"""
        # Convertir a HSV para mejor detección de colores
        hsv = cv2.cvtColor(screenshot, cv2.COLOR_BGR2HSV)
        
        # Rango de color azul de Teams (ajustar según necesidad)
        lower_blue = np.array([100, 150, 50])
        upper_blue = np.array([130, 255, 255])
        
        # Crear máscara para el color azul
        mask = cv2.inRange(hsv, lower_blue, upper_blue)
        
        # Buscar contornos
        contours, _ = cv2.findContours(mask, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
        
        return len(contours) > 0
        
    def detect_notification_badge(self, screenshot):
        """Detecta el badge rojo de notificaciones no leídas"""
        # Convertir a HSV
        hsv = cv2.cvtColor(screenshot, cv2.COLOR_BGR2HSV)
        
        # Rango de color rojo para el badge de notificaciones
        lower_red1 = np.array([0, 120, 70])
        upper_red1 = np.array([10, 255, 255])
        lower_red2 = np.array([170, 120, 70])
        upper_red2 = np.array([180, 255, 255])
        
        # Crear máscaras para el color rojo
        mask1 = cv2.inRange(hsv, lower_red1, upper_red1)
        mask2 = cv2.inRange(hsv, lower_red2, upper_red2)
        mask = mask1 + mask2
        
        # Buscar contornos circulares pequeños (badges)
        contours, _ = cv2.findContours(mask, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
        
        for contour in contours:
            area = cv2.contourArea(contour)
            # Los badges son pequeños, típicamente entre 50-500 píxeles
            if 50 < area < 500:
                # Verificar si es aproximadamente circular
                perimeter = cv2.arcLength(contour, True)
                circularity = 4 * np.pi * area / (perimeter * perimeter)
                if circularity > 0.6:  # Bastante circular
                    return True
        
        return False
        
    def detect_teams_window(self):
        """Detecta si hay una ventana de Teams activa con nuevos mensajes"""
        try:
            # Buscar ventanas de Teams
            windows = pyautogui.getAllWindows()
            teams_windows = [w for w in windows if 'teams' in w.title.lower() or 'microsoft teams' in w.title.lower()]
            
            for window in teams_windows:
                # Si el título contiene indicadores de mensajes no leídos
                title = window.title.lower()
                if '(' in title and ')' in title:
                    # Formato típico: "Microsoft Teams (2)" indica 2 mensajes no leídos
                    return True
                    
        except Exception as e:
            print(f"Error detectando ventana de Teams: {e}")
            
        return False
        
    def detect_notification_popup(self, screenshot):
        """Detecta ventanas emergentes de notificación de Teams"""
        # Buscar texto típico de notificaciones de Teams
        try:
            # Capturar solo la parte superior derecha donde aparecen las notificaciones
            height, width = screenshot.shape[:2]
            notification_area = screenshot[0:int(height*0.3), int(width*0.7):width]
            
            # Convertir a escala de grises para OCR
            gray = cv2.cvtColor(notification_area, cv2.COLOR_BGR2GRAY)
            
            # Aplicar threshold para mejorar el contraste
            _, thresh = cv2.threshold(gray, 127, 255, cv2.THRESH_BINARY)
            
            # Buscar rectángulos que podrían ser notificaciones
            contours, _ = cv2.findContours(thresh, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
            
            for contour in contours:
                area = cv2.contourArea(contour)
                # Las notificaciones son rectángulos medianos
                if 5000 < area < 50000:
                    x, y, w, h = cv2.boundingRect(contour)
                    # Verificar proporciones de un popup de notificación
                    if 2 < w/h < 6:  # Más ancho que alto
                        return True
                        
        except Exception as e:
            print(f"Error detectando popup de notificación: {e}")
            
        return False
        
    def check_teams_notifications(self):
        """Función principal para verificar notificaciones de Teams"""
        current_time = time.time()
        
        # Evitar spam de notificaciones
        if current_time - self.last_notification_time < self.notification_cooldown:
            return False
            
        try:
            # Capturar pantalla
            screenshot = self.capture_screen()
            
            # Verificar diferentes tipos de notificaciones
            has_badge = self.detect_notification_badge(screenshot)
            has_window_notification = self.detect_teams_window()
            has_popup = self.detect_notification_popup(screenshot)
            
            notification_detected = has_badge or has_window_notification or has_popup
            
            if notification_detected:
                self.last_notification_time = current_time
                print(f"🔔 NOTIFICACIÓN DE TEAMS DETECTADA! {time.strftime('%H:%M:%S')}")
                print(f"  - Badge rojo: {'✅' if has_badge else '❌'}")
                print(f"  - Ventana con mensajes: {'✅' if has_window_notification else '❌'}")
                print(f"  - Popup de notificación: {'✅' if has_popup else '❌'}")
                return True
                
        except Exception as e:
            print(f"Error verificando notificaciones: {e}")
            
        return False
        
    def save_debug_screenshot(self):
        """Guarda una captura de pantalla para debug"""
        screenshot = pyautogui.screenshot()
        timestamp = time.strftime("%Y%m%d_%H%M%S")
        filename = f"debug_teams_{timestamp}.png"
        screenshot.save(filename)
        print(f"Captura guardada: {filename}")

# Función de prueba
def test_teams_detector():
    detector = TeamsDetector()
    
    print("🔍 Probando detector de Teams...")
    print("Abre Teams y envía un mensaje a ti mismo para probar.")
    print("Presiona Ctrl+C para parar.\n")
    
    try:
        while True:
            if detector.check_teams_notifications():
                # Aquí puedes agregar acciones cuando se detecte una notificación
                # Por ejemplo: reproducir un sonido, enviar email, etc.
                pass
            else:
                print(f"📱 Monitoreando Teams... {time.strftime('%H:%M:%S')}")
                
            time.sleep(5)  # Verificar cada 5 segundos
            
    except KeyboardInterrupt:
        print("\n👋 Detector detenido.")

if __name__ == "__main__":
    test_teams_detector()