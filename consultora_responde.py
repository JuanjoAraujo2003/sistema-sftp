import csv, logging, time, paramiko
from datetime import datetime

# CONFIGURACIÓN
HOST = "127.0.0.1"
PORT = 22
USERNAME = "consultora_user"
PASSWORD = "Contrasena456!"
REMOTE_PATH = "/seguros/respuestas.csv"

# LOGS
logging.basicConfig(filename="C:\\SFTP\\consultora\\logs\\consultora_log.txt", level=logging.INFO)

def log(msg):
    timestamp = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
    logging.info(f"[{timestamp}] {msg}")
    print(msg)

# GENERAR CSV DE RESPUESTA
data = [
    ['12345', 'Aprobado'],
    ['12346', 'Rechazado']
]

path_local = "C:\\SFTP\\consultora\\respuestas.csv"

with open(path_local, 'w', newline='', encoding='utf-8') as f:
    writer = csv.writer(f)
    writer.writerow(['siniestro', 'estado'])
    writer.writerows(data)

log("✅ Archivo respuestas.csv generado en carpeta Consultora.")

# TRANSFERENCIA SFTP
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
