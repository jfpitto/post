import os
import random
from datetime import datetime
from instagrapi import Client
from PIL import Image, ImageDraw, ImageFont
from dotenv import load_dotenv

# Cargar variables de entorno
load_dotenv()
INSTAGRAM_USER = os.getenv("INSTAGRAM_USER")
INSTAGRAM_PASS = os.getenv("INSTAGRAM_PASS")

# Carpeta de salida
OUTPUT_DIR = "posts"
os.makedirs(OUTPUT_DIR, exist_ok=True)

TIPS = [
    "Configura alertas para accesos sospechosos en tus cuentas.",
    "Revisa periódicamente la configuración de seguridad de tus dispositivos.",
    "No conectes dispositivos externos de origen desconocido.",
    "Cierra sesión en todos los dispositivos al cambiar de contraseña.",
    "Evita aceptar cookies innecesarias en sitios web.",
    "Desactiva la geolocalización en aplicaciones que no lo requieran.",
    "Mantén tu sistema operativo optimizado y seguro.",
    "Verifica siempre la autenticidad de los remitentes de correo.",
    "Bloquea automáticamente dispositivos tras varios intentos fallidos.",
    "Evita usar información personal obvia en contraseñas.",
    "Mantén a salvo la información de tus tarjetas bancarias.",
    "No dejes tus dispositivos desbloqueados en lugares públicos.",
    "Usa redes privadas virtuales (VPN) para mayor anonimato.",
    "Elimina cuentas que ya no uses para reducir riesgos.",
    "Aprende a identificar sitios web seguros (HTTPS y candado).",
    "Configura autenticación biométrica donde sea posible.",
    "No descargues aplicaciones fuera de tiendas oficiales.",
    "Monitorea regularmente los permisos de aplicaciones instaladas.",
    "Realiza auditorías personales de seguridad digital cada cierto tiempo.",
    "Educa a tu entorno sobre buenas prácticas de ciberseguridad."
]

# Estilo de fuentes (asegúrate de tener arial.ttf, si no usa otra fuente)
FONT_TITLE = ImageFont.truetype("arial.ttf", 48)
FONT_TEXT = ImageFont.truetype("arial.ttf", 36)

def generar_imagen_tip(tip, output_path):
    import os, random
    from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance

    # Tamaño de imagen
    WIDTH, HEIGHT = 1080, 1080

    # Fondo degradado oscuro
    img = Image.new("RGB", (WIDTH, HEIGHT), (15, 15, 30))
    draw = ImageDraw.Draw(img)
    top_color = (20, 20, 40)
    bottom_color = (0, 40, 80)
    for y in range(HEIGHT):
        ratio = y / HEIGHT
        r = int(top_color[0]*(1-ratio) + bottom_color[0]*ratio)
        g = int(top_color[1]*(1-ratio) + bottom_color[1]*ratio)
        b = int(top_color[2]*(1-ratio) + bottom_color[2]*ratio)
        draw.line([(0, y), (WIDTH, y)], fill=(r, g, b))

    # Patrón de circuitos semi-transparente
    for _ in range(200):
        x1, y1 = random.randint(0, WIDTH), random.randint(0, HEIGHT)
        x2, y2 = x1 + random.randint(-50, 50), y1 + random.randint(-50, 50)
        draw.line((x1, y1, x2, y2), fill=(0, 100, 200, 30), width=1)

    # Destellos de luz aleatorios
    for _ in range(150):
        x, y = random.randint(0, WIDTH-1), random.randint(0, HEIGHT-1)
        draw.point((x, y), fill=(30, 200, 255, 50))

    # Fuentes
    try:
        FONT_TITLE = ImageFont.truetype(os.path.join("fonts", "Poppins-Bold.ttf"), 70)
        FONT_TEXT = ImageFont.truetype(os.path.join("fonts", "Poppins-Bold.ttf"), 50)
    except OSError:
        FONT_TITLE = ImageFont.truetype("arialbd.ttf", 70)
        FONT_TEXT = ImageFont.truetype("arialbd.ttf", 50)

    # Título centrado con efecto glow
    title = "SoyMasterSeguro"
    title_bbox = draw.textbbox((0,0), title, font=FONT_TITLE)
    title_w = title_bbox[2] - title_bbox[0]
    title_h = title_bbox[3] - title_bbox[1]
    title_x = (WIDTH - title_w) / 2
    title_y = 50
    # Glow: dibuja múltiples capas de sombra
    for glow in range(8, 0, -2):
        draw.text((title_x, title_y), title, font=FONT_TITLE, fill=(0, 150, 255, glow*15))
    draw.text((title_x, title_y), title, font=FONT_TITLE, fill=(0, 200, 255))

    # Íconos pequeños arriba del texto con efecto neón
    small_icons = ["iconos/escudo.png", "iconos/celular.png", "iconos/candado.png"]
    icon_size = 80
    spacing = 30
    total_width = len(small_icons) * icon_size + (len(small_icons)-1) * spacing
    start_x = (WIDTH - total_width) / 2
    y_icon = title_y + title_h + 20
    for i, path in enumerate(small_icons):
        icon = Image.open(path).convert("RGBA").resize((icon_size, icon_size))
        # Glow alrededor del icono
        glow_icon = icon.copy().filter(ImageFilter.GaussianBlur(8))
        img.paste(glow_icon, (int(start_x + i*(icon_size + spacing)), y_icon), glow_icon)
        img.paste(icon, (int(start_x + i*(icon_size + spacing)), y_icon), icon)

    # Texto centrado
    max_width = 900
    words = tip.split(" ")
    lines = []
    line = ""
    for word in words:
        test = line + word + " "
        bbox = draw.textbbox((0,0), test, font=FONT_TEXT)
        if bbox[2]-bbox[0] <= max_width:
            line = test
        else:
            lines.append(line.strip())
            line = word + " "
    lines.append(line.strip())

    line_height = FONT_TEXT.getsize("Ay")[1]+10 if hasattr(FONT_TEXT,'getsize') else 60
    total_text_height = line_height * len(lines)
    y_start = y_icon + icon_size + 50

    for i, line in enumerate(lines):
        bbox = draw.textbbox((0,0), line, font=FONT_TEXT)
        w_line = bbox[2]-bbox[0]
        x = (WIDTH - w_line) / 2
        y = y_start + i * line_height
        # Negrita simulada
        for dx, dy in [(0,0),(1,0),(0,1),(1,1)]:
            draw.text((x+dx, y+dy), line, font=FONT_TEXT, fill=(255,255,255))

    # Marca de agua grande debajo del texto
    watermark_path = "iconos/tips.png"
    watermark_icon = Image.open(watermark_path).convert("RGBA")
    watermark_size = 400
    watermark_icon = watermark_icon.resize((watermark_size, watermark_size))
    watermark_icon.putalpha(40)
    watermark_icon = watermark_icon.filter(ImageFilter.GaussianBlur(3))
    watermark_icon = watermark_icon.rotate(-15, expand=True)
    x_watermark = (WIDTH - watermark_size) / 2
    y_watermark = y_start + total_text_height + 40
    img.paste(watermark_icon, (int(x_watermark), int(y_watermark)), watermark_icon)

    # Guardar
    img.save(output_path)
    print(f"✅ Imagen profesional avanzada generada: {output_path}")



def publicar_post(img_path, caption):
    cl = Client()
    session_file = "session.json"

    if os.path.exists(session_file):
        print("🔑 Cargando sesión guardada...")
        cl.load_settings(session_file)
        try:
            cl.get_timeline_feed()
            print("✅ Sesión válida")
        except Exception:
            print("⚠️ Sesión inválida, haciendo login normal...")
            cl.login(INSTAGRAM_USER, INSTAGRAM_PASS)
            cl.dump_settings(session_file)
    else:
        print("⚠️ No existe sesión guardada, haciendo login...")
        cl.login(INSTAGRAM_USER, INSTAGRAM_PASS)
        cl.dump_settings(session_file)

    try:
        media = cl.photo_upload(img_path, caption)
        print("✅ Publicación realizada:", media.dict())
    except Exception as e:
        print("⚠️ Error al publicar:", e)

def job(publish=False):
    publicar_dir = "publicar"
    imagen_path = os.path.join(publicar_dir, "imagen.png")

    if os.path.exists(imagen_path):
        print(f"📌 Se encontró imagen personalizada: {imagen_path}")
        out = imagen_path
        tip = "Publicación especial con imagen personalizada"
    else:
        tip = random.choice(TIPS)
        filename = f"tip_{datetime.now().strftime('%Y%m%d_%H%M%S')}.jpg"
        out = os.path.join(OUTPUT_DIR, filename)
        generar_imagen_tip(tip, out)

    if publish:
        publicar_post(out, f"{tip}\n\n#CyberSeguridad #Tips #SeguridadInformática")

if __name__ == "__main__":
    print("Generador listo. Ejecuta job(publish=True) para publicar.")
    job(publish=True)
