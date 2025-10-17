# 🧩Sistema de Intercambio Seguro de Archivos CSV
### Proyecto: Seguros Globales ↔ Consultora
**Desarrollado en Python + SFTP (OpenSSH para Windows)**

---

## Descripción del proyecto

Este sistema implementa un flujo seguro de intercambio de archivos CSV entre **una empresa de seguros globales** y **una consultora**, usando **SFTP (Secure File Transfer Protocol)** en un entorno **On-Premise (local)**.  
El objetivo es automatizar el envío y recepción de archivos con datos de siniestros, reclamos y sus estados, garantizando el control de acceso, trazabilidad y seguridad.

---

## Tecnologías utilizadas

- 🐍 **Python 3.x**
- 🧩 **Librerías:** `paramiko`, `pandas`, `logging`
- 🔐 **Servidor SFTP (OpenSSH Server para Windows)**
- 🪟 **Windows 10 / 11**

---

## 📁 Estructura de carpetas
```
C:\SFTP
├── seguros
│ ├── reclamos.csv
│ └── logs
│ └── seguros_log.txt
└── consultora
├── respuestas.csv
└── logs
└── consultora_log.txt
```
---

## 🧱 Requisitos previos

1. **Instalar Python 3**  
   [https://www.python.org/downloads/](https://www.python.org/downloads/)  


---

2. **Instalar las dependencias:**
   ```bash
   pip install paramiko pandas


##  Activar OpenSSH Server en Windows

1. Abre **Configuración → Aplicaciones → Características opcionales → Agregar una característica**
2. Busca e instala **OpenSSH Server**  
   ➜ Esto habilita el servicio SFTP en tu equipo Windows.

---

## Inicia el servicio desde PowerShell (como administrador)

```powershell
Start-Service sshd
Set-Service -Name sshd -StartupType Automatic

```

---
## Verifica que el servicio esté activo
```powershell
Get-Service sshd
```
---
## Creacion de usuarios
```powershell
net user seguros_user password /add
net user consultora_user password /add
```

---
## Asignación de carpetas y permisos
```powershell
C:\SFTP\
├── seguros\│   
└── consultora\
```
Luego, asigna permisos de lectura/escritura a cada usuario en su respectiva carpeta.

---
## Configurar el servidor SFTP
Modificar el archivo:
```plaintext
C:\ProgramData\ssh\sshd_config
```

Edita con Bloc de notas (Ejecutar como administrador) y agrega al final:
```plaintext
Subsystem sftp internal-sftp

Match User seguros_user
    ChrootDirectory C:\SFTP
    ForceCommand internal-sftp
    AllowTcpForwarding no
    X11Forwarding no

Match User consultora_user
    ChrootDirectory C:\SFTP
    ForceCommand internal-sftp
    AllowTcpForwarding no
    X11Forwarding no
```
---
## Guarda los cambios y reinicia el servicio SSH:
```powershell
Restart-Service sshd
```

## Verifica la configuración
```powershell
Get-Service sshd
```
---
## Ejecución de los scripts Python
Ejecutar en vs code en el siguiente orden los scripts:
1. `python envio_seguros.py` 
2. `python recepcion_consultora.py`
---