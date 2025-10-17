import csv, logging, time, paramiko
from datetime import datetime

# CONFIGURACIÓN
HOST = "127.0.0.1"
PORT = 22
USERNAME = "seguros_user"
PASSWORD = "Contrasena123!"
REMOTE_PATH = "/consultora/reclamos.csv"

# LOGS
logging.basicConfig(filename="C:\\SFTP\\seguros\\logs\\seguros_log.txt", level=logging.INFO)

def log(msg):
    timestamp = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
    logging.info(f"[{timestamp}] {msg}")
    print(msg)

#GENERAR CSV
data = [
    ['12345', 15000, '2025-10-17', 'Daño por incendio'],
    ['12346', 2000, '2025-10-15', 'Rotura de parabrisas']
]

path_local = "C:\\SFTP\\seguros\\reclamos.csv"

with open(path_local, 'w', newline='', encoding='utf-8') as f:
    writer = csv.writer(f)
    writer.writerow(['numero_poliza', 'monto_reclamo', 'fecha_siniestro', 'descripcion'])
    writer.writerows(data)

log("✅ Archivo reclamos.csv generado en carpeta Seguros.")

#  TRANSFERENCIA SFTP
try:
    start = time.time()
    transport = paramiko.Transport((HOST, PORT))
    transport.connect(username=USERNAME, password=PASSWORD)
    sftp = paramiko.SFTPClient.from_transport(transport)

    sftp.put(path_local, REMOTE_PATH)
    sftp.close()
    transport.close()

    end = time.time()
    log(f"✅ Transferencia completada en {end - start:.2f} segundos.")
except Exception as e:
    log(f"❌ Error durante la transferencia: {e}")
