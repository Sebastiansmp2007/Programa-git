from flask import Flask, render_template, request, redirect
import mysql.connector
from datetime import datetime

app = Flask(__name__)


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
    return render_template("funciones.html")





#boton de funciones a nueva factura
@app.route("/facturas")
def facturas():
    return render_template("Nueva_factura.html")

#boton de funciones a inventarios
@app.route("/Inventarios")
def inventarios():
    return render_template("Inventarios.html")
#boton de funciones a admin
@app.route("/admin")
def admin():
    return render_template("admin.html")





#boton de inventarios a productos disponibles
@app.route("/Productos_disponibles")
def Productos_disponibles():
    return render_template("Productos_disponibles.html")
#boton de inventarios a activos corrientes
@app.route("/Activos_corrientes")
def Activos_corrientes():
    return render_template("Activos_corrientes.html")
#boton de inventarios a terrenos
@app.route("/Terrenos")
def terrenos():
    return render_template("Terrenos.html")
#boton de inventarios a maquinarias
@app.route("/Maquinarias")
def Maquinarias():
    return render_template("Maquinarias.html")
#boton de inventarios a equipo de oficina
@app.route("/Equipo_oficina")
def Equipo_oficina():
    return render_template("Equipo_oficina.html")
#boton de inventarios a utensilios
@app.route("/Utensilios")
def Utensilios():
    return render_template("Utensilios.html")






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


if __name__ == "__main__":
    app.run(debug=True)