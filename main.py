import time
import threading
from teams_detector import TeamsDetector
from mouse_keeper import MouseKeepAlive

class MiKitty:
    def __init__(self, mouse_interval=60, teams_check_interval=5):
        """
        MiKitty - Detector de Teams + Mantener equipo activo
        
        Args:
            mouse_interval (int): Segundos entre movimientos de mouse
            teams_check_interval (int): Segundos entre verificaciones de Teams
        """
        self.mouse_interval = mouse_interval
        self.teams_check_interval = teams_check_interval
        self.running = True
        
        # Componentes principales
        self.teams_detector = TeamsDetector()
        self.mouse_keeper = MouseKeepAlive(interval=mouse_interval)
        
        # Hilo para monitoreo de Teams
        self.teams_thread = None
        
    def teams_monitor_task(self):
        """Tarea asíncrona para monitorear notificaciones de Teams"""
        print(f"👀 Hilo de monitor de Teams iniciado (cada {self.teams_check_interval}s)")
        
        while self.running:
            try:
                # Verificar notificaciones de Teams
                if self.teams_detector.check_teams_notifications():
                    print("🔔 ¡NUEVA NOTIFICACIÓN DE TEAMS!")
                    self.on_teams_notification()
                else:
                    current_time = time.strftime("%H:%M:%S")
                    print(f"👀 Monitoreando Teams... {current_time}")
                
                # Esperar intervalo especificado
                time.sleep(self.teams_check_interval)
                
            except Exception as e:
                print(f"❌ Error monitoreando Teams: {e}")
                time.sleep(5)  # Esperar antes de reintentar
                
        print("👀 Hilo de monitor de Teams detenido")
        
    def on_teams_notification(self):
        """Acciones a ejecutar cuando se detecta una notificación de Teams"""
        print("🎉 Ejecutando acciones de notificación...")
        
        # 🔊 Reproducir sonido del sistema (descomenta para usar)
        # import winsound
        # winsound.Beep(1000, 500)  # Frecuencia 1000Hz, duración 500ms
        
        # 📝 Guardar timestamp en archivo
        timestamp = time.strftime("%Y-%m-%d %H:%M:%S")
        try:
            with open("teams_notifications.log", "a", encoding="utf-8") as f:
                f.write(f"{timestamp} - Notificación de Teams detectada\n")
        except Exception as e:
            print(f"Error guardando log: {e}")
            
    def start(self):
        """Inicia MiKitty con ambos componentes en paralelo"""
        print("🚀 MiKitty iniciado - Modo Asíncrono")
        print(f"🖱️  Mouse: cada {self.mouse_interval} segundos")
        #print(f"👀 Teams: cada {self.teams_check_interval} segundos")
        print("Presiona Ctrl+C para parar.\n")
        
        try:
            # Iniciar movimiento de mouse
            if not self.mouse_keeper.start():
                print("❌ Error iniciando mouse keeper")
                return
                
            # Iniciar monitoreo de Teams
            #self.teams_thread = threading.Thread(target=self.teams_monitor_task, daemon=True)
            #self.teams_thread.start()
            
            # Mantener el programa principal ejecutándose
            #while self.running and self.mouse_keeper.is_running():
            while self.mouse_keeper.is_running():
                time.sleep(1)
                
        except KeyboardInterrupt:
            print("\n🛑 Deteniendo MiKitty...")
        finally:
            self.stop()
            
    def stop(self):
        """Detiene todos los componentes de MiKitty"""
        print("🛑 Deteniendo todos los componentes...")
        self.running = False
        
        # Detener mouse keeper
        self.mouse_keeper.stop()
        
        # Esperar a que termine el hilo de Teams
        if self.teams_thread and self.teams_thread.is_alive():
            self.teams_thread.join(timeout=2)
            
        print("👋 MiKitty detenido. ¡Hasta la vista!")
        
    def get_status(self):
        """Obtiene el estado actual de MiKitty"""
        return {
            "mouse_running": self.mouse_keeper.is_running(),
            "teams_running": self.running and self.teams_thread and self.teams_thread.is_alive(),
            "mouse_interval": self.mouse_interval,
            "teams_interval": self.teams_check_interval
        }

def main():
    """Función principal con configuración por defecto"""
    # Configuración personalizable
    MOUSE_INTERVAL = 60    # Segundos entre movimientos de mouse
    TEAMS_INTERVAL = 5     # Segundos entre verificaciones de Teams
    
    # Crear e iniciar MiKitty
    mikitty = MiKitty(
        mouse_interval=MOUSE_INTERVAL,
        teams_check_interval=TEAMS_INTERVAL
    )
    
    mikitty.start()

if __name__ == "__main__":
    main()