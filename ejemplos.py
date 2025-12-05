"""
🐱 MiKitty - Ejemplo de uso asíncrono (versión modular)
Este archivo muestra diferentes configuraciones de uso con la nueva arquitectura
"""

from main import MiKitty
from mouse_keeper import MouseKeepAlive
from teams_detector import TeamsDetector
import time

def ejemplo_configuracion_rapida():
    """Configuración para verificaciones frecuentes"""
    print("⚡ Configuración RÁPIDA:")
    print("- Mouse cada 30 segundos")
    print("- Teams cada 3 segundos")
    
    mikitty = MiKitty(
        mouse_interval=30,    # Mouse cada 30 segundos
        teams_check_interval=3  # Teams cada 3 segundos
    )
    mikitty.start()

def ejemplo_configuracion_lenta():
    """Configuración para uso con menos frecuencia"""
    print("🐌 Configuración LENTA:")
    print("- Mouse cada 2 minutos")
    print("- Teams cada 10 segundos")
    
    mikitty = MiKitty(
        mouse_interval=120,   # Mouse cada 2 minutos
        teams_check_interval=10  # Teams cada 10 segundos
    )
    mikitty.start()

def ejemplo_configuracion_equilibrada():
    """Configuración equilibrada (recomendada)"""
    print("⚖️ Configuración EQUILIBRADA:")
    print("- Mouse cada 1 minuto")
    print("- Teams cada 5 segundos")
    
    mikitty = MiKitty(
        mouse_interval=60,    # Mouse cada 1 minuto
        teams_check_interval=5  # Teams cada 5 segundos
    )
    mikitty.start()

def ejemplo_solo_teams():
    """Solo monitorear Teams, sin movimiento de mouse"""
    print("👀 Solo MONITOR DE TEAMS:")
    print("- Mouse desactivado")
    print("- Teams cada 3 segundos")
    
    # Usar solo el detector de Teams
    teams_detector = TeamsDetector()
    
    print("🔍 Monitoreando solo Teams...")
    print("Presiona Ctrl+C para parar.\n")
    
    try:
        while True:
            if teams_detector.check_teams_notifications():
                print("🔔 ¡NUEVA NOTIFICACIÓN DE TEAMS!")
                timestamp = time.strftime("%Y-%m-%d %H:%M:%S")
                print(f"📝 {timestamp} - Notificación detectada")
            else:
                current_time = time.strftime("%H:%M:%S")
                print(f"👀 Monitoreando Teams... {current_time}")
            
            time.sleep(3)
            
    except KeyboardInterrupt:
        print("\n👋 Monitor de Teams detenido.")

def ejemplo_solo_mouse():
    """Solo mantener activo el equipo, sin Teams"""
    print("🖱️ Solo MANTENER ACTIVO:")
    print("- Mouse cada 30 segundos")
    print("- Teams desactivado")
    
    # Usar solo el mouse keeper
    mouse_keeper = MouseKeepAlive(interval=30)
    
    try:
        if mouse_keeper.start():
            print("🖱️ Manteniendo equipo activo...")
            print("Presiona Ctrl+C para parar.\n")
            
            while mouse_keeper.is_running():
                time.sleep(1)
        else:
            print("❌ Error iniciando mouse keeper")
            
    except KeyboardInterrupt:
        print("\n🛑 Deteniendo mouse keeper...")
    finally:
        mouse_keeper.stop()

def ejemplo_modo_avanzado():
    """Ejemplo con configuración avanzada y control de estado"""
    print("🛠️ Modo AVANZADO:")
    print("- Configuración dinámica")
    print("- Monitoreo de estado")
    print("- Control granular")
    
    # Crear instancia
    mikitty = MiKitty(mouse_interval=45, teams_check_interval=4)
    
    try:
        print("\n🚀 Iniciando MiKitty...")
        
        # Iniciar en un hilo separado para poder hacer otras cosas
        import threading
        mikitty_thread = threading.Thread(target=mikitty.start, daemon=True)
        mikitty_thread.start()
        
        # Esperar a que se inicialice
        time.sleep(2)
        
        # Monitorear estado cada 10 segundos
        for i in range(6):  # 1 minuto de monitoreo
            time.sleep(10)
            status = mikitty.get_status()
            print(f"\n📊 Estado #{i+1}:")
            print(f"  🖱️ Mouse activo: {'✅' if status['mouse_running'] else '❌'}")
            print(f"  👀 Teams activo: {'✅' if status['teams_running'] else '❌'}")
            print(f"  ⏱️ Intervalos: Mouse/{status['mouse_interval']}s, Teams/{status['teams_interval']}s")
        
        print("\n🏁 Finalizando ejemplo avanzado...")
        
    except KeyboardInterrupt:
        print("\n🛑 Ejemplo interrumpido por usuario")
    finally:
        mikitty.stop()

def ejemplo_test_componentes():
    """Prueba individual de cada componente"""
    print("🧪 TEST DE COMPONENTES:")
    print("Probando cada componente por separado...\n")
    
    # Test 1: Solo mouse por 20 segundos
    print("1️⃣ Probando MouseKeepAlive (20 segundos)...")
    mouse_keeper = MouseKeepAlive(interval=5, movement_distance=50)
    
    try:
        mouse_keeper.start()
        time.sleep(20)
    finally:
        mouse_keeper.stop()
    
    print("\n2️⃣ Probando TeamsDetector (10 verificaciones)...")
    teams_detector = TeamsDetector()
    
    for i in range(10):
        print(f"Verificación {i+1}/10...")
        if teams_detector.check_teams_notifications():
            print("🔔 Notificación detectada!")
        else:
            print("📱 Sin notificaciones")
        time.sleep(2)
    
    print("\n✅ Test de componentes completado!")

if __name__ == "__main__":
    print("🐱 MiKitty - Ejemplos de configuración (Versión Modular)")
    print("=" * 60)
    print()
    print("Elige una opción:")
    print("1. ⚡ Configuración rápida")
    print("2. 🐌 Configuración lenta") 
    print("3. ⚖️ Configuración equilibrada (recomendada)")
    print("4. 👀 Solo monitorear Teams")
    print("5. 🖱️ Solo mantener activo")
    print("6. 🛠️ Configuración personalizada")
    print("7. 🔧 Modo avanzado con monitoreo")
    print("8. 🧪 Test de componentes individuales")
    print()
    
    try:
        opcion = input("Ingresa tu opción (1-8): ").strip()
        print()
        
        if opcion == "1":
            ejemplo_configuracion_rapida()
        elif opcion == "2":
            ejemplo_configuracion_lenta()
        elif opcion == "3":
            ejemplo_configuracion_equilibrada()
        elif opcion == "4":
            ejemplo_solo_teams()
        elif opcion == "5":
            ejemplo_solo_mouse()
        elif opcion == "6":
            print("🛠️ Configuración personalizada:")
            mouse_interval = int(input("Intervalo de mouse (segundos): "))
            teams_interval = int(input("Intervalo de Teams (segundos): "))
            
            print(f"- Mouse cada {mouse_interval} segundos")
            print(f"- Teams cada {teams_interval} segundos")
            
            mikitty = MiKitty(
                mouse_interval=mouse_interval,
                teams_check_interval=teams_interval
            )
            mikitty.start()
        elif opcion == "7":
            ejemplo_modo_avanzado()
        elif opcion == "8":
            ejemplo_test_componentes()
        else:
            print("❌ Opción no válida. Usando configuración equilibrada por defecto.")
            ejemplo_configuracion_equilibrada()
            
    except KeyboardInterrupt:
        print("\n👋 ¡Hasta luego!")
    except ValueError:
        print("❌ Error: Ingresa números válidos.")
    except Exception as e:
        print(f"❌ Error inesperado: {e}")

def ejemplo_configuracion_rapida():
    """Configuración para verificaciones frecuentes"""
    print("⚡ Configuración RÁPIDA:")
    print("- Mouse cada 30 segundos")
    print("- Teams cada 3 segundos")
    
    mikitty = MiKitty(
        mouse_interval=30,    # Mouse cada 30 segundos
        teams_check_interval=3  # Teams cada 3 segundos
    )
    mikitty.start()

def ejemplo_configuracion_lenta():
    """Configuración para uso con menos frecuencia"""
    print("🐌 Configuración LENTA:")
    print("- Mouse cada 2 minutos")
    print("- Teams cada 10 segundos")
    
    mikitty = MiKitty(
        mouse_interval=120,   # Mouse cada 2 minutos
        teams_check_interval=10  # Teams cada 10 segundos
    )
    mikitty.start()

def ejemplo_configuracion_equilibrada():
    """Configuración equilibrada (recomendada)"""
    print("⚖️ Configuración EQUILIBRADA:")
    print("- Mouse cada 1 minuto")
    print("- Teams cada 5 segundos")
    
    mikitty = MiKitty(
        mouse_interval=60,    # Mouse cada 1 minuto
        teams_check_interval=5  # Teams cada 5 segundos
    )
    mikitty.start()

def ejemplo_solo_teams():
    """Solo monitorear Teams, sin movimiento de mouse"""
    print("👀 Solo MONITOR DE TEAMS:")
    print("- Mouse desactivado")
    print("- Teams cada 3 segundos")
    
    mikitty = MiKitty(
        mouse_interval=999999,  # Mouse prácticamente desactivado
        teams_check_interval=3  # Teams cada 3 segundos
    )
    mikitty.start()

def ejemplo_solo_mouse():
    """Solo mantener activo el equipo, sin Teams"""
    print("🖱️ Solo MANTENER ACTIVO:")
    print("- Mouse cada 30 segundos")
    print("- Teams desactivado")
    
    mikitty = MiKitty(
        mouse_interval=30,      # Mouse cada 30 segundos
        teams_check_interval=999999  # Teams prácticamente desactivado
    )
    mikitty.start()

if __name__ == "__main__":
    print("🐱 MiKitty - Ejemplos de configuración")
    print("=" * 50)
    print()
    print("Elige una opción:")
    print("1. ⚡ Configuración rápida")
    print("2. 🐌 Configuración lenta") 
    print("3. ⚖️ Configuración equilibrada (recomendada)")
    print("4. 👀 Solo monitorear Teams")
    print("5. 🖱️ Solo mantener activo")
    print("6. 🛠️ Configuración personalizada")
    print()
    
    try:
        opcion = input("Ingresa tu opción (1-6): ").strip()
        print()
        
        if opcion == "1":
            ejemplo_configuracion_rapida()
        elif opcion == "2":
            ejemplo_configuracion_lenta()
        elif opcion == "3":
            ejemplo_configuracion_equilibrada()
        elif opcion == "4":
            ejemplo_solo_teams()
        elif opcion == "5":
            ejemplo_solo_mouse()
        elif opcion == "6":
            print("🛠️ Configuración personalizada:")
            mouse_interval = int(input("Intervalo de mouse (segundos): "))
            teams_interval = int(input("Intervalo de Teams (segundos): "))
            
            print(f"- Mouse cada {mouse_interval} segundos")
            print(f"- Teams cada {teams_interval} segundos")
            
            mikitty = MiKitty(
                mouse_interval=mouse_interval,
                teams_check_interval=teams_interval
            )
            mikitty.start()
        else:
            print("❌ Opción no válida. Usando configuración equilibrada por defecto.")
            ejemplo_configuracion_equilibrada()
            
    except KeyboardInterrupt:
        print("\n👋 ¡Hasta luego!")
    except ValueError:
        print("❌ Error: Ingresa números válidos.")
    except Exception as e:
        print(f"❌ Error inesperado: {e}")