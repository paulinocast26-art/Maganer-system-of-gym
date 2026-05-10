from database import conectar

def verificar_usuario(usuario, password):
    db = conectar()
    cursor = db.cursor()
    cursor.execute("""
        SELECT id, usuario, rol
        FROM usuarios
        WHERE usuario=%s AND password=%s
    """, (usuario, password))
    datos = cursor.fetchone()
    db.close()
    return datos
