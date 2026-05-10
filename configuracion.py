from database import conectar

def obtener_configuracion():
    db = conectar()
    cursor = db.cursor()
    cursor.execute("SELECT nombre_gimnasio, tema FROM configuracion WHERE id = 1")
    datos = cursor.fetchone()
    db.close()
    return datos

def actualizar_configuracion(nombre, tema):
    db = conectar()
    cursor = db.cursor()
    cursor.execute("""
        UPDATE configuracion
        SET nombre_gimnasio=%s, tema=%s
        WHERE id = 1
    """, (nombre, tema))
    db.commit()
    db.close()
