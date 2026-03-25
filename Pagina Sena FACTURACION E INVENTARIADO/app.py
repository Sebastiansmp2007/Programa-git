from flask import Flask, render_template, request, redirect, jsonify, session
import mysql.connector
from datetime import datetime

app = Flask(__name__)
app.secret_key = "clave"

def conectar():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="12345",
        database="base_productos"
    )




# Pagian principal 
@app.route("/")
def pagina_principal():
    return render_template("Pagina_principal.html")

# boton de pagina principal a funciones 
@app.route("/funciones")
def funciones():
    if "usuario" not in session:
        return redirect("/login")
    return render_template("funciones.html")


#boton de login 
@app.route("/login")
def login():
    return render_template("login.html")

@app.route("/verificar_login", methods=["POST"])
def verificar_login():

    datos = request.json
    usuario = datos["usuario"]
    password = datos["password"]

    conexion = conectar()
    cursor = conexion.cursor()

    sql = """
    SELECT * 
    FROM `usuarios plataforma`
    WHERE `NOMBRE DE USUSARIO PLATAFORMA`=%s
    AND `CONTRASEÑA PLATAFORMA`=%s
    """

    cursor.execute(sql,(usuario,password))

    resultado = cursor.fetchone()

    conexion.close()

    if resultado:

        session["usuario"] = usuario

        return {"estado":"ok"}

    else:
        return {"estado":"error"}
    
    



#boton de funciones a nueva factura
@app.route("/facturas")
def facturas():
    if "usuario" not in session:
        return redirect("/login")
    return render_template("Nueva_factura.html")

#boton de funciones a inventarios
@app.route("/Inventarios")
def inventarios():
    if "usuario" not in session:
        return redirect("/login")
    return render_template("Inventarios.html")
#boton de funciones a admin
@app.route("/admin")
def admin():
    if "usuario" not in session:
        return redirect("/login")
    return render_template("admin.html")






# Menu para hacer facturas
@app.route("/facturacion")
def facturacion():
    conexion = conectar()
    cursor = conexion.cursor()
    sql = """
    SELECT `Nombre producto`, `Valor monetario`, `Cantidad`
    FROM `productos disponibles`
    """
    cursor.execute(sql)
    productos = cursor.fetchall()
    conexion.close()
    return render_template("Nueva_factura.html", productos=productos)
@app.route("/guardar_factura", methods=["POST"])
def guardar_factura():
    usuario = "admin"
    fecha = datetime.now()
    productos = request.form.getlist("producto")
    cantidades = request.form.getlist("cantidad")
    valores = request.form.getlist("valor")
    conexion = conectar()
    cursor = conexion.cursor()
    total = 0
    for i in range(len(productos)):
        subtotal = float(valores[i]) * int(cantidades[i])
        total += subtotal
    sql_factura = """
    INSERT INTO facturas (fecha, usuario, total)
    VALUES (%s,%s,%s)
    """
    cursor.execute(sql_factura, (fecha, usuario, total))
    id_factura = cursor.lastrowid
    for i in range(len(productos)):
        subtotal = float(valores[i]) * int(cantidades[i])
        sql_detalle = """
        INSERT INTO detalle_factura
        (id_factura, producto, cantidad, valor_unitario, subtotal)
        VALUES (%s,%s,%s,%s,%s)
        """
        cursor.execute(sql_detalle,
            (id_factura, productos[i], cantidades[i], valores[i], subtotal)
        )
        sql_update = """
        UPDATE `productos disponibles`
        SET `Cantidad` = `Cantidad` - %s
        WHERE `Nombre producto` = %s
        """
        cursor.execute(sql_update, (cantidades[i], productos[i]))
    conexion.commit()
    conexion.close()

    return redirect("/historial")


# Historial de facturas
@app.route("/historial")
def historial():
    conexion = conectar()
    cursor = conexion.cursor()
    sql = """
    SELECT id, fecha, usuario, total
    FROM facturas
    ORDER BY id DESC
    """
    cursor.execute(sql)
    facturas = cursor.fetchall()
    conexion.close()
    return render_template("Historial_facturas.html", facturas=facturas)


    #ruta para productos disponibles
@app.route("/Productos_disponibles")
def Productos_disponibles():
    if "usuario" not in session:
        return redirect("/login")

    conexion = conectar()
    cursor = conexion.cursor()

    sql = """
    SELECT 
        `idProductos_disponibles`,
        `Nombre producto`,
        `Tipo`,
        `Cantidad`,
        `Ubicacion`,
        `Valor monetario`,
        `Notas adicionales`
    FROM `productos disponibles`
    """

    cursor.execute(sql)
    productos = cursor.fetchall()

    conexion.close()

    return render_template("Productos_disponibles.html", productos=productos)

#ruta para agregar producto nuevo
@app.route("/agregar_producto")
def vista_agregar_producto():
    if "usuario" not in session:
        return redirect("/login")
    return render_template("agregar_producto.html")

#ruta para guardar productos en la base datos
@app.route("/guardar_producto", methods=["POST"])
def guardar_producto():
    nombre = request.form["nombre"]
    tipo = request.form["tipo"]
    cantidad = request.form["cantidad"]
    ubicacion = request.form["ubicacion"]
    valor = request.form["valor"]
    notas = request.form["notas"]

    conexion = conectar()
    cursor = conexion.cursor()
    sql = """
    INSERT INTO `productos disponibles`
    (`Nombre producto`, `Tipo`, `Cantidad`, `Ubicacion`, `Valor monetario`, `Notas adicionales`)
    VALUES (%s, %s, %s, %s, %s, %s)
    """
    cursor.execute(sql, (nombre, tipo, cantidad, ubicacion, valor, notas))
    conexion.commit()
    conexion.close()
    return redirect("/Productos_disponibles")

#ruta para modificar producto
@app.route("/editar_producto/<int:id>")
def editar_producto(id):
    conexion = conectar()
    cursor = conexion.cursor()
    sql = """
    SELECT 
        `idProductos_disponibles`,
        `Nombre producto`,
        `Tipo`,
        `Cantidad`,
        `Ubicacion`,
        `Valor monetario`,
        `Notas adicionales`
    FROM `productos disponibles`
    WHERE `idProductos_disponibles` = %s
    """

    cursor.execute(sql, (id,))
    producto = cursor.fetchone()
    conexion.close()
    return render_template("editar_producto.html", producto=producto)
#ruta para actualizar productos ya existentes
@app.route("/actualizar_producto", methods=["POST"])
def actualizar_producto():
    id = request.form["id"]
    nombre = request.form["nombre"]
    tipo = request.form["tipo"]
    cantidad = request.form["cantidad"]
    ubicacion = request.form["ubicacion"]
    valor = request.form["valor"]
    notas = request.form["notas"]

    conexion = conectar()
    cursor = conexion.cursor()

    sql = """
    UPDATE `productos disponibles`
    SET 
        `Nombre producto`=%s,
        `Tipo`=%s,
        `Cantidad`=%s,
        `Ubicacion`=%s,
        `Valor monetario`=%s,
        `Notas adicionales`=%s
    WHERE `idProductos_disponibles`=%s
    """

    cursor.execute(sql, (nombre, tipo, cantidad, ubicacion, valor, notas, id))
    conexion.commit()
    conexion.close()

    return redirect("/Productos_disponibles")
#ruta para eliminar un producto
@app.route("/eliminar_producto/<int:id>")
def eliminar_producto(id):
    conexion = conectar()
    cursor = conexion.cursor()

    sql = "DELETE FROM `productos disponibles` WHERE `idProductos_disponibles` = %s"
    cursor.execute(sql, (id,))
    conexion.commit()
    conexion.close()

    return redirect("/Productos_disponibles")





#Ruta a activos corrientes
@app.route("/Activos_corrientes")
def Activos_corrientes():
    if "usuario" not in session:
        return redirect("/login")

    conexion = conectar()
    cursor = conexion.cursor()
    sql = """
    SELECT 
        `idACTIVOS CORRIENTES`,
        `NOMBRE`,
        `CANTIDAD`,
        `UBICACION`,
        `FECHA DE CADUCIDAD`,
        `NOTAS ADICIONALES`
    FROM `activos corrientes`
    """
    cursor.execute(sql)
    activos = cursor.fetchall()
    conexion.close()
    return render_template("Activos_corrientes.html", activos=activos)

#eliminar activo
@app.route("/eliminar_activo/<int:id>")
def eliminar_activo(id):
    conexion = conectar()
    cursor = conexion.cursor()
    sql = "DELETE FROM `activos corrientes` WHERE `idACTIVOS CORRIENTES` = %s"
    cursor.execute(sql, (id,))
    conexion.commit()
    conexion.close()
    return redirect("/Activos_corrientes")

#agregar activo
@app.route("/agregar_activo")
def vista_agregar_activo():
    return render_template("agregar_activo.html")
#guardar activo
@app.route("/guardar_activo", methods=["POST"])
def guardar_activo():
    nombre = request.form["nombre"]
    cantidad = request.form["cantidad"]
    ubicacion = request.form["ubicacion"]
    fecha = request.form["fecha"]
    notas = request.form["notas"]
    conexion = conectar()
    cursor = conexion.cursor()
    sql = """
    INSERT INTO `activos corrientes`
    (`NOMBRE`, `CANTIDAD`, `UBICACION`, `FECHA DE CADUCIDAD`, `NOTAS ADICIONALES`)
    VALUES (%s,%s,%s,%s,%s)
    """

    cursor.execute(sql, (nombre, cantidad, ubicacion, fecha, notas))
    conexion.commit()
    conexion.close()
    return redirect("/Activos_corrientes")
#editar activo
@app.route("/editar_activo/<int:id>")
def editar_activo(id):
    conexion = conectar()
    cursor = conexion.cursor()
    sql = """
    SELECT 
        `idACTIVOS CORRIENTES`,
        `NOMBRE`,
        `CANTIDAD`,
        `UBICACION`,
        `FECHA DE CADUCIDAD`,
        `NOTAS ADICIONALES`
    FROM `activos corrientes`
    WHERE `idACTIVOS CORRIENTES` = %s
    """
    cursor.execute(sql, (id,))
    activo = cursor.fetchone()
    conexion.close()
    return render_template("editar_activo.html", activo=activo)
#guardar cambios en el activo
@app.route("/actualizar_activo", methods=["POST"])
def actualizar_activo():
    id = request.form["id"]
    nombre = request.form["nombre"]
    cantidad = request.form["cantidad"]
    ubicacion = request.form["ubicacion"]
    fecha = request.form["fecha"]
    notas = request.form["notas"]
    conexion = conectar()
    cursor = conexion.cursor()
    sql = """
    UPDATE `activos corrientes`
    SET 
        `NOMBRE`=%s,
        `CANTIDAD`=%s,
        `UBICACION`=%s,
        `FECHA DE CADUCIDAD`=%s,
        `NOTAS ADICIONALES`=%s
    WHERE `idACTIVOS CORRIENTES`=%s
    """
    cursor.execute(sql, (nombre, cantidad, ubicacion, fecha, notas, id))
    conexion.commit()
    conexion.close()
    return redirect("/Activos_corrientes")





#Ruta a terrenos
@app.route("/Terrenos")
def Terrenos():

    conexion = conectar()
    cursor = conexion.cursor()

    sql = """
    SELECT 
    `idTERRENOS`,
    `NOMBRE`,
    `CARACTERISTICAS`,
    `UBICACION`,
    `NOTAS ADICIONALES`
    FROM terrenos
    """

    cursor.execute(sql)
    terrenos = cursor.fetchall()

    conexion.close()

    return render_template("Terrenos.html", terrenos=terrenos)

#eliminar terreno
@app.route("/eliminar_terreno/<int:id>")
def eliminar_terreno(id):

    conexion = conectar()
    cursor = conexion.cursor()

    sql = "DELETE FROM terrenos WHERE idTERRENOS = %s"
    cursor.execute(sql, (id,))

    conexion.commit()
    conexion.close()

    return redirect("/Terrenos")

#Agregar terreno
@app.route("/agregar_terreno")
def agregar_terreno():

    return render_template("agregar_terreno.html")
#guardar terreno
@app.route("/guardar_terreno", methods=["POST"])
def guardar_terreno():

    nombre = request.form["nombre"]
    caracteristicas = request.form["caracteristicas"]
    ubicacion = request.form["ubicacion"]
    notas = request.form["notas"]

    conexion = conectar()
    cursor = conexion.cursor()

    sql = """
    INSERT INTO terrenos
    (NOMBRE, CARACTERISTICAS, UBICACION, `NOTAS ADICIONALES`)
    VALUES (%s,%s,%s,%s)
    """

    cursor.execute(sql,(nombre,caracteristicas,ubicacion,notas))

    conexion.commit()
    conexion.close()

    return redirect("/Terrenos")
#editar terreno
@app.route("/editar_terreno/<int:id>")
def editar_terreno(id):

    conexion = conectar()
    cursor = conexion.cursor()

    sql = """
    SELECT 
    idTERRENOS,
    NOMBRE,
    CARACTERISTICAS,
    UBICACION,
    `NOTAS ADICIONALES`
    FROM terrenos
    WHERE idTERRENOS = %s
    """

    cursor.execute(sql,(id,))
    terreno = cursor.fetchone()

    conexion.close()

    return render_template("editar_terreno.html", terreno=terreno)
#actualizar terreno
@app.route("/actualizar_terreno", methods=["POST"])
def actualizar_terreno():

    id = request.form["id"]
    nombre = request.form["nombre"]
    caracteristicas = request.form["caracteristicas"]
    ubicacion = request.form["ubicacion"]
    notas = request.form["notas"]

    conexion = conectar()
    cursor = conexion.cursor()

    sql = """
    UPDATE terrenos
    SET 
    NOMBRE=%s,
    CARACTERISTICAS=%s,
    UBICACION=%s,
    `NOTAS ADICIONALES`=%s
    WHERE idTERRENOS=%s
    """

    cursor.execute(sql,(nombre,caracteristicas,ubicacion,notas,id))

    conexion.commit()
    conexion.close()

    return redirect("/Terrenos")






#ruta a maquinarias
@app.route("/Maquinaria")
def Maquinaria():

    conexion = conectar()
    cursor = conexion.cursor()
    sql = """
    SELECT 
    idMAQUINARIA,
    NOMBRE,
    CANTIDAD,
    UBICACION,
    `NOTAS ADICIONALES`
    FROM maquinaria
    """
    cursor.execute(sql)
    maquinaria = cursor.fetchall()
    conexion.close()
    return render_template("Maquinarias.html", maquinaria=maquinaria)


#agregar maquinaria
@app.route("/agregar_maquinaria")
def agregar_maquinaria():

    return render_template("agregar_maquinaria.html")


#guardar maquinaria
@app.route("/guardar_maquinaria", methods=["POST"])
def guardar_maquinaria():

    nombre = request.form["nombre"]
    cantidad = request.form["cantidad"]
    ubicacion = request.form["ubicacion"]
    notas = request.form["notas"]

    conexion = conectar()
    cursor = conexion.cursor()

    sql = """
    INSERT INTO maquinaria
    (NOMBRE, CANTIDAD, UBICACION, `NOTAS ADICIONALES`)
    VALUES (%s,%s,%s,%s)
    """

    cursor.execute(sql,(nombre,cantidad,ubicacion,notas))

    conexion.commit()
    conexion.close()

    return redirect("/Maquinaria")


#editar maquinaria
@app.route("/editar_maquinaria/<int:id>")
def editar_maquinaria(id):

    conexion = conectar()
    cursor = conexion.cursor()

    sql = """
    SELECT 
    idMAQUINARIA,
    NOMBRE,
    CANTIDAD,
    UBICACION,
    `NOTAS ADICIONALES`
    FROM maquinaria
    WHERE idMAQUINARIA=%s
    """

    cursor.execute(sql,(id,))
    maquina = cursor.fetchone()

    conexion.close()

    return render_template("editar_maquinaria.html", maquina=maquina)

#actualizar maquinaria
@app.route("/actualizar_maquinaria", methods=["POST"])
def actualizar_maquinaria():

    id = request.form["id"]
    nombre = request.form["nombre"]
    cantidad = request.form["cantidad"]
    ubicacion = request.form["ubicacion"]
    notas = request.form["notas"]

    conexion = conectar()
    cursor = conexion.cursor()

    sql = """
    UPDATE maquinaria
    SET 
    NOMBRE=%s,
    CANTIDAD=%s,
    UBICACION=%s,
    `NOTAS ADICIONALES`=%s
    WHERE idMAQUINARIA=%s
    """

    cursor.execute(sql,(nombre,cantidad,ubicacion,notas,id))

    conexion.commit()
    conexion.close()

    return redirect("/Maquinaria")

#eliminar maquinaria
@app.route("/eliminar_maquinaria/<int:id>")
def eliminar_maquinaria(id):

    conexion = conectar()
    cursor = conexion.cursor()

    sql = "DELETE FROM maquinaria WHERE idMAQUINARIA = %s"
    cursor.execute(sql,(id,))

    conexion.commit()
    conexion.close()

    return redirect("/Maquinaria")





#ruta a equipo de oficina
@app.route("/Equipo_oficina")
def Equipo_oficina():

    conexion = conectar()
    cursor = conexion.cursor()

    sql = """
SELECT 
`idEQUIPO DE OFICINA`,
`NOMBRE`,
`CANTIDAD`,
`UBICACION`,
`CARACTERISTICAS`,
`NOTAS ADICIONALES`
FROM `equipo de oficina`
"""

    cursor.execute(sql)
    equipos = cursor.fetchall()

    conexion.close()

    return render_template("Equipo_oficina.html", equipos=equipos)

# AGREGAR EQUIPO
@app.route("/agregar_equipo")
def agregar_equipo():

    return render_template("agregar_equipo.html")


# GUARDAR EQUIPO
@app.route("/guardar_equipo", methods=["POST"])
def guardar_equipo():

    nombre = request.form["nombre"]
    cantidad = request.form["cantidad"]
    ubicacion = request.form["ubicacion"]
    caracteristicas = request.form["caracteristicas"]
    notas = request.form["notas"]

    conexion = conectar()
    cursor = conexion.cursor()

    sql = """
    INSERT INTO `equipo de oficina`
    (NOMBRE, CANTIDAD, UBICACION, CARACTERISTICAS, `NOTAS ADICIONALES`)
    VALUES (%s,%s,%s,%s,%s)
    """

    cursor.execute(sql,(nombre,cantidad,ubicacion,caracteristicas,notas))

    conexion.commit()
    conexion.close()

    return redirect("/Equipo_oficina")


# EDITAR EQUIPO
@app.route("/editar_equipo/<int:id>")
def editar_equipo(id):

    conexion = conectar()
    cursor = conexion.cursor()

    sql = """
    SELECT 
    `idEQUIPO DE OFICINA`,
    NOMBRE,
    CANTIDAD,
    UBICACION,
    CARACTERISTICAS,
    `NOTAS ADICIONALES`
    FROM `equipo de oficina`
    WHERE `idEQUIPO DE OFICINA`=%s
    """

    cursor.execute(sql,(id,))
    equipo = cursor.fetchone()

    conexion.close()

    return render_template("editar_equipo.html", equipo=equipo)


# ACTUALIZAR EQUIPO
@app.route("/actualizar_equipo", methods=["POST"])
def actualizar_equipo():

    id = request.form["id"]
    nombre = request.form["nombre"]
    cantidad = request.form["cantidad"]
    ubicacion = request.form["ubicacion"]
    caracteristicas = request.form["caracteristicas"]
    notas = request.form["notas"]

    conexion = conectar()
    cursor = conexion.cursor()

    sql = """
    UPDATE `equipo de oficina`
    SET 
    NOMBRE=%s,
    CANTIDAD=%s,
    UBICACION=%s,
    CARACTERISTICAS=%s,
    `NOTAS ADICIONALES`=%s
    WHERE `idEQUIPO DE OFICINA`=%s
    """

    cursor.execute(sql,(nombre,cantidad,ubicacion,caracteristicas,notas,id))

    conexion.commit()
    conexion.close()

    return redirect("/Equipo_oficina")


# ELIMINAR EQUIPO
@app.route("/eliminar_equipo/<int:id>")
def eliminar_equipo(id):

    conexion = conectar()
    cursor = conexion.cursor()

    sql = "DELETE FROM `equipo de oficina` WHERE `idEQUIPO DE OFICINA`=%s"
    cursor.execute(sql,(id,))

    conexion.commit()
    conexion.close()

    return redirect("/Equipo_oficina")





#ruta a utensilios
@app.route("/Utensilios")
def Utensilios():

    conexion = conectar()
    cursor = conexion.cursor()

    sql = """
    SELECT 
    `idUTENSILIOS`,
    NOMBRE,
    CANTIDAD,
    FUNCION,
    CARACTERISTICAS,
    `NOTAS ADICIONALES`
    FROM utensilios
    """

    cursor.execute(sql)
    utensilios = cursor.fetchall()

    conexion.close()

    return render_template("Utensilios.html", utensilios=utensilios)

#Guardar utensilio
@app.route("/guardar_utensilio", methods=["POST"])
def guardar_utensilio():

    nombre = request.form["nombre"]
    cantidad = request.form["cantidad"]
    funcion = request.form["funcion"]
    caracteristicas = request.form["caracteristicas"]
    notas = request.form["notas"]

    conexion = conectar()
    cursor = conexion.cursor()

    sql = """
    INSERT INTO utensilios
    (NOMBRE, CANTIDAD, FUNCION, CARACTERISTICAS, `NOTAS ADICIONALES`)
    VALUES (%s,%s,%s,%s,%s)
    """

    cursor.execute(sql,(nombre,cantidad,funcion,caracteristicas,notas))

    conexion.commit()
    conexion.close()

    return redirect("/Utensilios")

#Editar utensilio
@app.route("/editar_utensilio/<int:id>")
def editar_utensilio(id):

    conexion = conectar()
    cursor = conexion.cursor()

    sql = """
    SELECT 
    `idUTENSILIOS`,
    NOMBRE,
    CANTIDAD,
    FUNCION,
    CARACTERISTICAS,
    `NOTAS ADICIONALES`
    FROM utensilios
    WHERE `idUTENSILIOS`=%s
    """

    cursor.execute(sql,(id,))
    utensilio = cursor.fetchone()

    conexion.close()

    return render_template("editar_utensilio.html", utensilio=utensilio)

#Actualizar utensilio
@app.route("/actualizar_utensilio", methods=["POST"])
def actualizar_utensilio():

    id = request.form["id"]
    nombre = request.form["nombre"]
    cantidad = request.form["cantidad"]
    funcion = request.form["funcion"]
    caracteristicas = request.form["caracteristicas"]
    notas = request.form["notas"]

    conexion = conectar()
    cursor = conexion.cursor()

    sql = """
    UPDATE utensilios
    SET 
    NOMBRE=%s,
    CANTIDAD=%s,
    FUNCION=%s,
    CARACTERISTICAS=%s,
    `NOTAS ADICIONALES`=%s
    WHERE idUTENSILIOS=%s
    """

    cursor.execute(sql,(nombre,cantidad,funcion,caracteristicas,notas,id))

    conexion.commit()
    conexion.close()

    return redirect("/Utensilios")

#Agreagar utensilio
@app.route("/agregar_utensilio")
def agregar_utensilio():

    return render_template("agregar_utensilio.html")

#Eliminar
@app.route("/eliminar_utensilio/<int:id>")
def eliminar_utensilio(id):

    conexion = conectar()
    cursor = conexion.cursor()

    sql = "DELETE FROM utensilios WHERE idUTENSILIOS=%s"
    cursor.execute(sql,(id,))

    conexion.commit()
    conexion.close()

    return redirect("/Utensilios")





if __name__ == "__main__":
    app.run(debug=True)