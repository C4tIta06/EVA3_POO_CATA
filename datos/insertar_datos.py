from datos.conexion import obtener_sesion

def insertar_objeto(objeto):
    sesion = obtener_sesion()
    try:
        sesion.add(objeto)
        sesion.commit()
        print("Objeto insertado correctamente.")
        return True
    except Exception as e:
        sesion.rollback()
        print(f"Error al insertar: {e}")
        return False
    finally:
        sesion.close()