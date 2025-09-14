# Cyber Bot Instagram - Proyecto listo

## ¿Qué contiene?
- `main.py` - Generador de imágenes y función para publicar en Instagram usando `instagrapi`.
- `config.py` - Lee credenciales desde `.env`.
- `requirements.txt` - Dependencias a instalar.
- `tips/tips.txt` - Tips de ciberseguridad de ejemplo.
- `templates/base_template.png` - Plantilla de fondo oscuro y moderno.
- `iconos/` - Iconos PNG transparentes usados por las plantillas.

## Instalación rápida
```bash
python -m venv venv
source venv/bin/activate  # o venv\Scripts\activate en Windows
pip install -r requirements.txt
```

## Configuración
1. Rellena `.env` con tu usuario y contraseña de Instagram.
2. Si quieres publicar automáticamente, en `main.py` cambia `job(publish=False)` por `job(publish=True)` **solo después** de haber probado la generación de imagen y la sesión de `instagrapi` correctamente.
3. Ejecuta:
```bash
python main.py
```

## Notas importantes
- `instagrapi` usa un cliente que puede requerir verificación en Instagram (por SMS, 2FA, o checkpoint). Recomendamos probar primero con una cuenta de prueba.
- Si prefieres subir las imágenes a Cloudinary y usar la Instagram Graph API oficial, puedo ayudarte a integrar esa opción (necesita cuenta de Facebook, Instagram Business y App configurada).
