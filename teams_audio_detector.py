import pyaudio
import numpy as np
import time
from scipy import signal
import threading

class TeamsAudioDetector:
    def __init__(self):
        self.is_listening = False
        self.audio_stream = None
        self.last_notification_time = 0
        self.notification_cooldown = 5  # segundos
        
        # Configuración de audio
        self.chunk_size = 1024
        self.sample_rate = 44100
        self.format = pyaudio.paInt16
        
        # Características del sonido de Teams (aproximadas)
        # El sonido de Teams tiene frecuencias principales alrededor de 800-1200 Hz
        self.target_frequencies = [800, 1000, 1200]
        self.frequency_tolerance = 50
        
    def start_listening(self):
        """Inicia el monitoreo de audio"""
        try:
            self.audio = pyaudio.PyAudio()
            self.audio_stream = self.audio.open(
                format=self.format,
                channels=1,
                rate=self.sample_rate,
                input=True,
                frames_per_buffer=self.chunk_size
            )
            self.is_listening = True
            print("🎤 Monitor de audio iniciado...")
            
        except Exception as e:
            print(f"Error iniciando audio: {e}")
            
    def stop_listening(self):
        """Detiene el monitoreo de audio"""
        self.is_listening = False
        if self.audio_stream:
            self.audio_stream.stop_stream()
            self.audio_stream.close()
        if hasattr(self, 'audio'):
            self.audio.terminate()
        print("🎤 Monitor de audio detenido.")
        
    def analyze_audio_chunk(self, audio_data):
        """Analiza un fragmento de audio para detectar el sonido de Teams"""
        try:
            # Convertir bytes a array numpy
            audio_array = np.frombuffer(audio_data, dtype=np.int16)
            
            # Calcular FFT para análisis de frecuencias
            fft = np.fft.fft(audio_array)
            freqs = np.fft.fftfreq(len(fft), 1/self.sample_rate)
            
            # Obtener magnitudes y solo frecuencias positivas
            magnitudes = np.abs(fft[:len(fft)//2])
            freqs = freqs[:len(freqs)//2]
            
            # Buscar picos en las frecuencias objetivo
            teams_score = 0
            for target_freq in self.target_frequencies:
                # Encontrar índices cerca de la frecuencia objetivo
                freq_mask = (freqs >= target_freq - self.frequency_tolerance) & \
                           (freqs <= target_freq + self.frequency_tolerance)
                
                if np.any(freq_mask):
                    max_magnitude = np.max(magnitudes[freq_mask])
                    # Normalizar y sumar al score
                    teams_score += max_magnitude / np.max(magnitudes) if np.max(magnitudes) > 0 else 0
            
            # Detectar si es probablemente el sonido de Teams
            threshold = 0.8  # Ajustar según necesidad
            return teams_score > threshold
            
        except Exception as e:
            print(f"Error analizando audio: {e}")
            return False
    
    def listen_for_teams_sound(self):
        """Función principal de escucha en hilo separado"""
        while self.is_listening:
            try:
                # Leer chunk de audio
                audio_data = self.audio_stream.read(self.chunk_size, exception_on_overflow=False)
                
                # Analizar si es el sonido de Teams
                if self.analyze_audio_chunk(audio_data):
                    current_time = time.time()
                    
                    # Evitar spam de detecciones
                    if current_time - self.last_notification_time > self.notification_cooldown:
                        self.last_notification_time = current_time
                        print(f"🔊 SONIDO DE TEAMS DETECTADO! {time.strftime('%H:%M:%S')}")
                        return True
                        
            except Exception as e:
                print(f"Error en escucha de audio: {e}")
                time.sleep(0.1)
                
        return False
        
    def start_monitoring_thread(self):
        """Inicia el monitoreo en un hilo separado"""
        self.start_listening()
        if self.is_listening:
            self.thread = threading.Thread(target=self.listen_for_teams_sound, daemon=True)
            self.thread.start()
            return True
        return False

# Función de prueba
def test_audio_detector():
    detector = TeamsAudioDetector()
    
    print("🎵 Probando detector de audio de Teams...")
    print("Reproduce el sonido de notificación de Teams para probar.")
    print("Presiona Ctrl+C para parar.\n")
    
    if not detector.start_monitoring_thread():
        print("❌ No se pudo iniciar el monitor de audio.")
        return
    
    try:
        while True:
            time.sleep(1)
            
    except KeyboardInterrupt:
        print("\n👋 Detector de audio detenido.")
        detector.stop_listening()

if __name__ == "__main__":
    test_audio_detector()