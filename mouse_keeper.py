import pyautogui
from joker import obtener_chiste
import time
import threading

class MouseKeepAlive:
    def __init__(self, interval=60, movement_distance=100):
        """
        Clase para mantener el equipo activo moviendo el mouse
        
        Args:
            interval (int): Segundos entre movimientos del mouse
            movement_distance (int): Píxeles de movimiento (ida y vuelta)
        """
        self.interval = interval
        self.movement_distance = movement_distance
        self.running = False
        self.thread = None
        
        # Configuración de seguridad
        pyautogui.FAILSAFE = True  # Esquina superior izquierda para parar
        pyautogui.PAUSE = 0.1      # Pausa entre comandos
        
    def _mouse_movement_task(self):
        """Tarea interna que ejecuta el movimiento del mouse"""
        print(f"🖱️  Hilo de movimiento de mouse iniciado (cada {self.interval}s)")
        
        # Frames de animación del ratón (comentado para mostrar chistes)
        # mouse_frames = [
        #     """
        # ╭─────╮
        # │ ● ● │    🖱️ Moviendo ratón...
        # │  ^  │    ~~~~~~~~~~~~~~~~~~~>
        # ╰─────╯
        #     """,
        #     """
        # ╭─────╮
        # │ ◉ ◉ │         🖱️ Moviendo ratón...
        # │  v  │         ~~~~~~~~~~~~~~~~~~~>
        # ╰─────╯
        #     """,
        #     """
        # ╭─────╮
        # │ ○ ○ │              🖱️ Moviendo ratón...
        # │  -  │              ~~~~~~~~~~~~~~~~~~~>
        # ╰─────╯
        #     """
        # ]
        # frame_index = 0
        
        while self.running:
            try:
                current_time = time.strftime("%H:%M:%S")
                # Mostrar chiste en vez de animación
                chiste = obtener_chiste()
                print(f"🖱️  {current_time}\n{chiste}\n{'-'*40}")

                # Si quieres desactivar la animación, descomenta el siguiente return
                # return

                # Obtener posición actual para restaurar después
                current_x, current_y = pyautogui.position()

                # Movimiento sutil del ratón (ida y vuelta)
                pyautogui.moveRel(self.movement_distance, 0, duration=0.2)   # mover a la derecha
                time.sleep(0.1)
                pyautogui.moveRel(-self.movement_distance, 0, duration=0.2)  # volver

                # Clic muy suave para simular actividad
                pyautogui.click(duration=0.1)

                # Restaurar posición original
                pyautogui.moveTo(current_x, current_y, duration=0.2)

                # Esperar intervalo especificado
                time.sleep(self.interval)

            except pyautogui.FailSafeException:
                print("🛑 FailSafe activado - Mouse movido a esquina superior izquierda")
                self.stop()
                break
            except Exception as e:
                print(f"❌ Error en movimiento de mouse: {e}")
                time.sleep(5)  # Esperar antes de reintentar

        print("🖱️  Hilo de movimiento de mouse detenido")
        
    def start(self):
        """Inicia el hilo de movimiento del mouse"""
        if self.running:
            print("⚠️  El movimiento de mouse ya está ejecutándose")
            return False
            
        self.running = True
        self.thread = threading.Thread(target=self._mouse_movement_task, daemon=True)
        self.thread.start()
        return True
        
    def stop(self):
        """Detiene el hilo de movimiento del mouse"""
        if not self.running:
            return
            
        print("🛑 Deteniendo movimiento de mouse...")
        self.running = False
        
        # Esperar a que termine el hilo
        if self.thread and self.thread.is_alive():
            self.thread.join(timeout=2)
            
    def is_running(self):
        """Verifica si el movimiento de mouse está activo"""
        return self.running and self.thread and self.thread.is_alive()
        
    def set_interval(self, new_interval):
        """Cambia el intervalo de movimiento (requiere reinicio)"""
        self.interval = new_interval
        print(f"🔄 Intervalo de mouse actualizado a {new_interval} segundos")
        
    def set_movement_distance(self, new_distance):
        """Cambia la distancia de movimiento"""
        self.movement_distance = new_distance
        print(f"🔄 Distancia de movimiento actualizada a {new_distance} píxeles")

# Funciones de utilidad para uso directo
def quick_start_mouse(interval=60):
    """Inicio rápido con configuración por defecto"""
    mouse_keeper = MouseKeepAlive(interval=interval)
    mouse_keeper.start()
    return mouse_keeper

def test_mouse_keeper():
    """Función de prueba para el MouseKeepAlive"""
    print("🧪 Probando MouseKeepAlive...")
    print("El mouse se moverá cada 10 segundos para prueba")
    print("Presiona Ctrl+C para parar o mueve el mouse a la esquina superior izquierda\n")
    
    mouse_keeper = MouseKeepAlive(interval=10, movement_distance=50)
    
    try:
        mouse_keeper.start()
        
        # Mantener ejecutándose hasta interrupción
        while mouse_keeper.is_running():
            time.sleep(1)
            
    except KeyboardInterrupt:
        print("\n🛑 Prueba interrumpida por usuario")
    finally:
        mouse_keeper.stop()
        print("👋 Prueba finalizada")

if __name__ == "__main__":
    test_mouse_keeper()