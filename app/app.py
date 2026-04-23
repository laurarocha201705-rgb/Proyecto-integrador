# from flask import Flask, render_template, request, flash
# from conexion import f_ConecxionBD
# from werkzeug.security import generate_password_hash,check_password_hash
# app = Flask(__name__)
# # -------------------------------------- #
# # VARIABLE DE LA BASE DE DATOS.
# # -------------------------------------- #
# app.secret_key = 'Marcela'

# bd = f_ConecxionBD(app)
# conexion = bd.mysql

# # -------------------------------------- #
# # CREAMOS LA RUTA PRINCIPAL 
# # -------------------------------------- #
# @app.route("/")
# def home():
#     return render_template("index.html")
# # -------------------------------------- #
# # CREAMOS LA RUTA DEL LOGIN/REGISTRO 
# # -------------------------------------- #
# @app.route("/login")
# def login():
    
#     if request.method == 'POST':
#         vUsuario = request.form['vEmailIni']
#         vContrasena = request.form['vContraIni']
        
#         cursor = conexion.connection.cursor()
#         qInfoUsuario = 'SELECT correo, contrasena FROM victima WHERE correo =%s AND contrasena =%s'
#         cursor.execute(qInfoUsuario,(vUsuario,vContrasena))
#         user = cursor.fetchone()
#         cursor.close()

#         if user is not None and user[5] == vUsuario and user[6] == vContrasena:
            
#             return render_template("frmenuprincipal.html")
#         else:
            
#             flash('Usuario incorrecto, por favor verifique nuevamente.')
#             return render_template("login.html")
    
#     return render_template("login.html")
# # -------------------------------------- #
# # CREAMOS LA RUTA DEL INGR DEL USUARIO 
# # -------------------------------------- #
# @app.route("/frmenuprincipal")
# def menuprincipal():
#         return render_template("frmenuprincipal.html")

    
# if __name__ == '__main__':
#     app.run(debug=True,port=5001)
# from flask import Flask, render_template, request, flash, redirect, jsonify
# from conexion import f_ConecxionBD
# from werkzeug.security import check_password_hash

# app = Flask(__name__)
# app.secret_key = 'Marcela'

# # -------------------------------------- #
# # Conexión manual a la base de datos
# # -------------------------------------- #
# bd = f_ConecxionBD()
# bd.conectar()
# conexion = bd.connection

# if conexion is None or not conexion.is_connected():
#     print("⚠️ No se pudo establecer conexión con MySQL.")
# else:
#     print("✅ Conexión lista para usar.")


# # -------------------------------------- #
# # RUTA PRINCIPAL
# # -------------------------------------- #
# @app.route("/")
# def home():
#     return render_template("index.html")

# # -------------------------------------- #
# # RUTA DE LOGIN / REGISTRO
# # -------------------------------------- #
# @app.route("/login", methods=['GET', 'POST'])
# def login():
#     if request.method == 'POST':
#         vUsuario = request.form['vEmailIni']
#         vContrasena = request.form['vContraIni']

#         cursor = conexion.cursor()
#         qInfoUsuario = 'SELECT correo, contrasena, nom_vic FROM victima WHERE correo = %s'
#         cursor.execute(qInfoUsuario, (vUsuario,))
#         user = cursor.fetchone()
#         cursor.close()

#         if user and user[0] == vUsuario and user[1] == vContrasena:
#             nombre_usuario = user[2]
#             correo_usuario = user[0]
#             return render_template("frmenuprincipal.html", nombre=nombre_usuario, correo=correo_usuario)

#         else:
#             flash('Usuario o contraseña incorrectos, por favor verifique nuevamente.')
#             return render_template("login.html")
#     cursor = conexion.cursor()
#     qInfoTipoDoc = 'SELECT id_tipo_documento, nom_tipo_documento FROM documento WHERE reg_estado = "ACTIVO" '
#     cursor.execute(qInfoTipoDoc)
#     vTipoDoc = cursor.fetchall()
    
#     cursor.close()
#     cursor = conexion.cursor()
#     qInfoTipoGenero = 'SELECT id_gen, nom_gen FROM genero WHERE reg_estado = "ACTIVO" '
#     cursor.execute(qInfoTipoGenero)
#     vGenero = cursor.fetchall()
    
#     cursor.close()
#     cursor = conexion.cursor()
#     qTipoRH = 'SELECT id_rh, nom_rh FROM rh WHERE reg_estado = "ACTIVO" '
#     cursor.execute(qTipoRH)
#     vTipoRH = cursor.fetchall()
#     cursor.close()
#     return render_template("login.html", vTipoDoc=vTipoDoc, vGenero=vGenero, vTipoRH=vTipoRH,)

# # -------------------------------------- #
# # MENÚ PRINCIPAL DEL USUARIO
# # -------------------------------------- #
# @app.route("/frmenuprincipal")
# def menuprincipal():
#     return render_template("frmenuprincipal.html")
# # -------------------------------------- #
# # REGISTRO DE NUEVO USUARIO
# # -------------------------------------- #
# @app.route("/registro", methods=["GET", "POST"])
# def registro():
#     if request.method == "POST":
#         vNombres01 = request.form.get("vNombres01")
#         vEmailNuevo = request.form.get("vEmailNuevo")
#         vEmailNuevoConf = request.form.get("vEmailNuevoConf")
#         vNumIdentifi = request.form.get("vNumIdentifi")
#         vAutorizacion = request.form.get("vAutorizacion")

#         # Validaciones básicas
#         if not vAutorizacion:
#             return jsonify({"estado": "error", "mensaje": "Debes autorizar el tratamiento de datos personales."})

#         if vEmailNuevo != vEmailNuevoConf:
#             return jsonify({"estado": "error", "mensaje": "Los correos no coinciden."})

#         if not vNumIdentifi.isdigit():
#             return jsonify({"estado": "error", "mensaje": "El número de identificación debe ser numérico."})

#         # Verificar si ya existe
#         cursor = conexion.cursor()
#         cursor.execute(
#             "SELECT correo, num_doc FROM victima WHERE correo = %s OR num_doc = %s",
#             (vEmailNuevo, vNumIdentifi)
#         )
#         if cursor.fetchone():
#             cursor.close()
#             return jsonify({"estado": "error", "mensaje": "El usuario o número de identificación ya está registrado."})

#         # Insertar el nuevo usuario
#         qInsert = """
#             INSERT INTO victima (
#                 nom_vic, nom02_vict, apellido_vict, apellido02_vict, 
#                 tipo_docu, num_doc, tipo_gen, tipo_rh, 
#                 fec_nac, telefono, direccion, correo, contrasena, reg_estado
#             ) VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, 'ACTIVO')
#         """
#         datos = (
#             vNombres01, request.form.get("vNombres02"), request.form.get("vApellidos01"), request.form.get("vApellidos02"),
#             request.form.get("vTipoDocument"), vNumIdentifi, request.form.get("vGenero"), request.form.get("vTipoRH"),
#             request.form.get("vFecNaci"), request.form.get("vNumero"), request.form.get("vDireccion"),
#             vEmailNuevo, request.form.get("vContraNueva")
#         )
#         cursor.execute(qInsert, datos)
#         conexion.commit()
#         cursor.close()

#         return jsonify({"estado": "ok", "mensaje": "Usuario creado exitosamente. ¡Ya puedes iniciar sesión!"})

#     # Si es GET, mostrar la página normalmente
#     cursor = conexion.cursor()
#     cursor.execute('SELECT id_tipo_documento, nom_tipo_documento FROM documento WHERE reg_estado = "ACTIVO"')
#     vTipoDoc = cursor.fetchall()
#     cursor.execute('SELECT id_genero, nom_genero FROM genero WHERE reg_estado = "ACTIVO"')
#     vGenero = cursor.fetchall()
#     cursor.execute('SELECT id_tipo_rh, nom_tipo_rh FROM tipo_rh WHERE reg_estado = "ACTIVO"')
#     vTipoRH = cursor.fetchall()
#     cursor.close()

#     return render_template("login.html", vTipoDoc=vTipoDoc, vGenero=vGenero, vTipoRH=vTipoRH)

# if __name__ == '__main__':
#     app.run(debug=True, port=5001)

# ---------------------------------------------
# AUTORA: Laura Rocha
# FECHA: 2025-10-23
# ARCHIVO: app.py (versión corregida)
# ---------------------------------------------

from flask import Flask, render_template, request, flash, redirect, jsonify,send_file,current_app
from conexion import f_ConecxionBD
from werkzeug.security import check_password_hash, generate_password_hash
from validaciones_login import f_ValidarLogin, f_ValidarRegistro  # ✅ Se importa también f_ValidarRegistro
from reportlab.lib import colors
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, Image
from reportlab.lib.pagesizes import letter
from reportlab.lib.styles import getSampleStyleSheet
from datetime import datetime   
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.enums import TA_CENTER, TA_JUSTIFY
from reportlab.platypus import Paragraph
from reportlab.lib.units import inch
import io
import os

app = Flask(__name__)
app.secret_key = 'Marcela'

# -------------------------------------- #
# CONEXIÓN A LA BASE DE DATOS
# -------------------------------------- #
bd = f_ConecxionBD()
bd.conectar()
conexion = bd.connection

if conexion is None or not conexion.is_connected():
    print("⚠️ No se pudo establecer conexión con MySQL.")
else:
    print("✅ Conexión lista para usar.")

# --------------------------
# Función para agregar footer
# --------------------------
from reportlab.lib.units import inch
def agregar_footer(canvas, doc):
    page_num = canvas.getPageNumber()
    text = f"Página {page_num}"
    canvas.saveState()
    canvas.setFont('Helvetica', 9)
    canvas.drawCentredString(letter[0] / 2, 0.5 * inch, text)
    canvas.restoreState()
    
# -------------------------------------- #
# RUTA PRINCIPAL
# -------------------------------------- #
@app.route("/")
def home():
    return render_template("index.html")

# -------------------------------------- #
# RUTA DE LOGIN
# -------------------------------------- #
@app.route("/login", methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        vUsuario = request.form.get('vEmailIni', '').strip()
        vContrasena = request.form.get('vContraIni', '').strip()

        #  Validación del login
        es_valido, mensaje = f_ValidarLogin(vUsuario, vContrasena)
        if not es_valido:
            flash(mensaje)
            return redirect("/login")

        cursor = conexion.cursor()
        qBuscarCorreo = '''
            SELECT id_vic, correo, contrasena, nom_vic 
            FROM victima 
            WHERE correo = %s AND reg_estado = "ACTIVO"
        '''
        cursor.execute(qBuscarCorreo, (vUsuario,))
        user = cursor.fetchone()
        cursor.close()

        if not user:
            flash('El correo ingresado no existe o está inactivo. Verifique e intente nuevamente.')
            return redirect("/login")

        id_vic = user[0]
        correo_usuario = user[1]
        contrasena_bd = user[2]
        nombre_usuario = user[3]

        #  Validar contraseña (encriptada o no)
        if check_password_hash(contrasena_bd, vContrasena) or contrasena_bd == vContrasena:
            #  Redirigir correctamente al menú principal con todos los datos
            return redirect(f"/frmenuprincipal?nombre={nombre_usuario}&correo={correo_usuario}")
        else:
            flash('La contraseña ingresada es incorrecta. Intente nuevamente.')
            return redirect("/login")

    #  Si es GET, cargar combos para el registro
    cursor = conexion.cursor()
    cursor.execute('SELECT id_tipo_documento, nom_tipo_documento FROM documento WHERE reg_estado = "ACTIVO"')
    vTipoDoc = cursor.fetchall()

    cursor.execute('SELECT id_gen, nom_gen FROM genero WHERE reg_estado = "ACTIVO"')
    vGenero = cursor.fetchall()

    cursor.execute('SELECT id_rh, nom_rh FROM rh WHERE reg_estado = "ACTIVO"')
    vTipoRH = cursor.fetchall()
    cursor.close()

    return render_template("login.html", vTipoDoc=vTipoDoc, vGenero=vGenero, vTipoRH=vTipoRH)


# -------------------------------------- #
# MENÚ PRINCIPAL DEL USUARIO
# -------------------------------------- #
@app.route("/frmenuprincipal", methods=["GET"])
def menuprincipal():
    nombre_usuario = request.args.get("nombre")
    correo_usuario = request.args.get("correo")

    if not correo_usuario:
        print("⚠️ No se recibió correo_usuario en la ruta /frmenuprincipal")
        return "Correo del usuario no recibido", 400

    #  Buscar ID del usuario
    cursor = conexion.cursor(dictionary=True)
    cursor.execute("SELECT id_vic FROM victima WHERE correo = %s", (correo_usuario,))
    user = cursor.fetchone()

    if not user:
        print(f"⚠️ No se encontró usuario con correo: {correo_usuario}")
        return "Usuario no encontrado", 404

    id_vic = user["id_vic"]

    #  Cargar tipos de problema y mensajes
    cursor.execute("SELECT id_tipo_problema, nom_tipo_problema FROM tipo_de_problema WHERE reg_estado='ACTIVO'")
    tipos_problema = cursor.fetchall()
    cursor.execute("SELECT nom_foro, descripcion FROM foro_comunitario WHERE reg_estado='ACTIVO'")
    mensajes = cursor.fetchall()
    cursor.close()

    print(f"✅ Usuario {correo_usuario} con id_vic={id_vic}")

    return render_template(
        "frmenuprincipal.html",
        nombre=nombre_usuario,
        correo=correo_usuario,
        id_vic=id_vic,
        mensajes=mensajes,
        tipos_problema=tipos_problema
    )
# -------------------------------------- #
# INSERTAR QUEJA
# -------------------------------------- #
@app.route("/insert_queja", methods=["POST"])
def insert_queja():
    descripcion = request.form.get("descripcion")
    id_vic = request.form.get("id_vic")
    id_tipo_problema = request.form.get("id_tipo_problema")

    if not descripcion or not id_tipo_problema or not id_vic:
        return jsonify({"estado": "error", "mensaje": "Faltan campos requeridos"}), 400

    try:
        cursor = conexion.cursor()
        cursor.execute("""
            INSERT INTO queja (descripcion, id_vic, id_tipo_problema, reg_estado, fec_creacion)
            VALUES (%s, %s, %s, 'ACTIVO', NOW())
        """, (descripcion, id_vic, id_tipo_problema))
        conexion.commit()
        cursor.close()
        return jsonify({"estado": "ok", "mensaje": "✅ Queja registrada correctamente."})
    except Exception as e:
        print("❌ Error insertando queja:", e)
        return jsonify({"estado": "error", "mensaje": "Error interno del servidor"}), 500


# -------------------------------------- #
# INSERTAR PETICIÓN
# -------------------------------------- #
@app.route("/insert_peticion", methods=["POST"])
def insert_peticion():
    asunto = request.form.get("asunto_peticion")
    descripcion = request.form.get("descripcion")
    id_vic = request.form.get("id_vic")

    if not asunto or not descripcion or not id_vic:
        return jsonify({"estado": "error", "mensaje": "Faltan campos requeridos"}), 400

    try:
        cursor = conexion.cursor()
        cursor.execute("""
            INSERT INTO peticion (asunto_peticion, descripcion, id_vic, reg_estado, fec_creacion)
            VALUES (%s, %s, %s, 'ACTIVO', NOW())
        """, (asunto, descripcion, id_vic))
        conexion.commit()
        cursor.close()
        return jsonify({"estado": "ok", "mensaje": "✅ Petición registrada correctamente."})
    except Exception as e:
        print("❌ Error insertando petición:", e)
        return jsonify({"estado": "error", "mensaje": "Error interno del servidor"}), 500
# -------------------------------------- #
# VER QUEJAS
# -------------------------------------- #
@app.route("/ver_quejas/<int:id_vic>")
def ver_quejas(id_vic):
    cursor = conexion.cursor(dictionary=True)
    cursor.execute("""
        SELECT q.id_queja, q.descripcion, t.nom_tipo_problema, q.reg_estado
        FROM queja q
        INNER JOIN tipo_de_problema t ON q.id_tipo_problema = t.id_tipo_problema
        WHERE q.id_vic = %s
    """, (id_vic,))
    quejas = cursor.fetchall()
    cursor.close()
    return jsonify(quejas)

# -------------------------------------- #
# VER PETICIONES POR USUARIO
# -------------------------------------- #
@app.route("/ver_peticiones/<int:id_vic>")
def ver_peticiones(id_vic):
    try:
        print(f"📨 Ver peticiones: llamado con id_vic={id_vic}")
        cursor = conexion.cursor(dictionary=True)
        cursor.execute("""
            SELECT id_peticion, asunto_peticion, descripcion, reg_estado
            FROM peticion
            WHERE id_vic = %s AND reg_estado = 'ACTIVO'
            ORDER BY id_peticion DESC
        """, (id_vic,))
        peticiones = cursor.fetchall()
        print("✅ Peticiones encontradas:", peticiones)
        cursor.close()
        return jsonify(peticiones)
    except Exception as e:
        print("❌ Error consultando peticiones:", e)
        return jsonify([]), 500
    
# -------------------------------------- #
# CONSULTAR QUEJA POR ID
# -------------------------------------- #
@app.route("/consultar_queja/<int:id_queja>")
def consultar_queja(id_queja):
    try:
        cursor = conexion.cursor(dictionary=True)
        cursor.execute("""
            SELECT q.id_queja, q.descripcion, q.id_tipo_problema, t.nom_tipo_problema, q.reg_estado
            FROM queja q
            INNER JOIN tipo_de_problema t ON q.id_tipo_problema = t.id_tipo_problema
            WHERE q.id_queja = %s
        """, (id_queja,))
        queja = cursor.fetchone()
        cursor.close()
        return jsonify(queja)
    except Exception as e:
        print("❌ Error consultando queja:", e)
        return jsonify({"error": "Error consultando la queja"}), 500


# -------------------------------------- #
# MODIFICAR QUEJA
# -------------------------------------- #
@app.route("/modificar_queja", methods=["POST"])
def modificar_queja():
    id_queja = request.form.get("id_queja")
    descripcion = request.form.get("descripcion")
    id_tipo_problema = request.form.get("id_tipo_problema")

    if not id_queja or not descripcion or not id_tipo_problema:
        return jsonify({"estado": "error", "mensaje": "Faltan campos obligatorios."}), 400

    try:
        cursor = conexion.cursor()
        cursor.execute("""
            UPDATE queja
            SET descripcion = %s, id_tipo_problema = %s
            WHERE id_queja = %s
        """, (descripcion, id_tipo_problema, id_queja))
        conexion.commit()
        cursor.close()
        return jsonify({"estado": "ok", "mensaje": "✅ Queja actualizada correctamente."})
    except Exception as e:
        print("❌ Error modificando queja:", e)
        return jsonify({"estado": "error", "mensaje": "Error interno del servidor"}), 500


# -------------------------------------- #
# CONSULTAR PETICIÓN POR ID
# -------------------------------------- #
@app.route("/consultar_peticion/<int:id_peticion>")
def consultar_peticion(id_peticion):
    try:
        cursor = conexion.cursor(dictionary=True)
        cursor.execute("""
            SELECT id_peticion, asunto_peticion, descripcion, reg_estado
            FROM peticion
            WHERE id_peticion = %s
        """, (id_peticion,))
        peticion = cursor.fetchone()
        cursor.close()
        return jsonify(peticion)
    except Exception as e:
        print("❌ Error consultando petición:", e)
        return jsonify({"error": "Error consultando la petición"}), 500


# -------------------------------------- #
# MODIFICAR PETICIÓN
# -------------------------------------- #
@app.route("/modificar_peticion", methods=["POST"])
def modificar_peticion():
    id_peticion = request.form.get("id_peticion")
    asunto_peticion = request.form.get("asunto_peticion")
    descripcion = request.form.get("descripcion")

    if not id_peticion or not asunto_peticion or not descripcion:
        return jsonify({"estado": "error", "mensaje": "Faltan campos obligatorios."}), 400

    try:
        cursor = conexion.cursor()
        cursor.execute("""
            UPDATE peticion
            SET asunto_peticion = %s, descripcion = %s
            WHERE id_peticion = %s
        """, (asunto_peticion, descripcion, id_peticion))
        conexion.commit()
        cursor.close()
        return jsonify({"estado": "ok", "mensaje": "✅ Petición actualizada correctamente."})
    except Exception as e:
        print("❌ Error modificando petición:", e)
        return jsonify({"estado": "error", "mensaje": "Error interno del servidor"}), 500
    
# -------------------------------------- #
# REPORTE DE QUEJAS
# -------------------------------------- #
@app.route("/reporte_quejas/<int:id_vic>")
def reporte_quejas(id_vic):
    try:
        cursor = conexion.cursor(dictionary=True)

        # Datos del usuario
        cursor.execute("""
            SELECT nom_vic, nom02_vict, apellido_vict, apellido02_vict
            FROM victima
            WHERE id_vic = %s
        """, (id_vic,))
        victima = cursor.fetchone()

        # Quejas del usuario con fecha
        cursor.execute("""
            SELECT q.id_queja, q.descripcion, t.nom_tipo_problema, q.reg_estado, q.fec_creacion
            FROM queja q
            INNER JOIN tipo_de_problema t ON q.id_tipo_problema = t.id_tipo_problema
            WHERE q.id_vic = %s
            ORDER BY ABS(q.id_queja) ASC
        """, (id_vic,))
        quejas = cursor.fetchall()
        cursor.close()

        buffer = io.BytesIO()
        pdf = SimpleDocTemplate(
            buffer,
            pagesize=letter,
            topMargin=30,
            bottomMargin=40,
            leftMargin=40,
            rightMargin=40
        )

        elements = []

        # Logo
        ruta_logo = os.path.join(current_app.root_path, "static/images/Reparar el pasado.png")
        if os.path.exists(ruta_logo):
            logo = Image(ruta_logo, width=100, height=100)
            logo.hAlign = 'CENTER'
            elements.append(logo)
            elements.append(Spacer(1, 8))

        # Estilos
        styles = getSampleStyleSheet()
        styles.add(ParagraphStyle(name='Centered', alignment=TA_CENTER))

        # Nombre completo
        if victima:
            nombre_completo = f"{victima['nom_vic']} {victima['nom02_vict'] or ''} {victima['apellido_vict']} {victima['apellido02_vict'] or ''}".strip()
        else:
            nombre_completo = "Usuario desconocido"

        # Título y fecha
        titulo = Paragraph(f"Reporte de Quejas del Usuario: <b>{nombre_completo}</b>", styles['Title'])
        elements.append(titulo)
        elements.append(Spacer(1, 10))
        fecha_texto = Paragraph(f"<b>Fecha de generación:</b> {datetime.now().strftime('%d/%m/%Y %H:%M:%S')}", styles['Centered'])
        elements.append(fecha_texto)
        elements.append(Spacer(1, 20))

        # Tabla
        encabezado = ["ID", "Descripción", "Tipo de Problema", "Estado", "Fecha de Registro"]
        filas = [encabezado]

        if not quejas:
            filas.append(["—", "Sin registros", "—", "—", "—"])
        else:
            for q in quejas:
                filas.append([
                    q["id_queja"],
                    Paragraph(q["descripcion"], ParagraphStyle(name="Desc", fontSize=9, leading=11, alignment=TA_JUSTIFY)),
                    Paragraph(q["nom_tipo_problema"], ParagraphStyle(name="Tipo", fontSize=9, alignment=TA_CENTER)),
                    q["reg_estado"],
                    q["fec_creacion"].strftime("%d/%m/%Y") if q["fec_creacion"] else "—"
                ])

        tabla = Table(filas, colWidths=[40, 180, 120, 80, 100])
        tabla.setStyle(TableStyle([
            ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#0b2540')),
            ('TEXTCOLOR', (0, 0), (-1, 0), colors.white),
            ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
            ('FONTSIZE', (0, 0), (-1, 0), 10),
            ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
            ('VALIGN', (0, 0), (-1, -1), 'TOP'),
            ('GRID', (0, 0), (-1, -1), 0.8, colors.grey),
            ('ROWBACKGROUNDS', (0, 1), (-1, -1), [colors.whitesmoke, colors.lightgrey]),
        ]))
        elements.append(tabla)

        pdf.build(elements, onFirstPage=agregar_footer, onLaterPages=agregar_footer)
        buffer.seek(0)

        return send_file(
            buffer,
            as_attachment=True,
            download_name="reporte_quejas.pdf",
            mimetype="application/pdf"
        )

    except Exception as e:
        print("❌ Error generando PDF de quejas:", e)
        return "Error generando el reporte", 500


# -------------------------------------- #
# REPORTE DE PETICIONES
# -------------------------------------- #
@app.route("/reporte_peticiones/<int:id_vic>")
def reporte_peticiones(id_vic):
    try:
        cursor = conexion.cursor(dictionary=True)

        # Datos del usuario
        cursor.execute("""
            SELECT nom_vic, nom02_vict, apellido_vict, apellido02_vict
            FROM victima
            WHERE id_vic = %s
        """, (id_vic,))
        victima = cursor.fetchone()

        # Peticiones del usuario con fecha
        cursor.execute("""
            SELECT id_peticion, asunto_peticion, descripcion, reg_estado, fec_creacion
            FROM peticion
            WHERE id_vic = %s
            ORDER BY ABS(id_peticion) ASC
        """, (id_vic,))
        peticiones = cursor.fetchall()
        cursor.close()

        buffer = io.BytesIO()
        pdf = SimpleDocTemplate(
            buffer,
            pagesize=letter,
            topMargin=30,
            bottomMargin=40,
            leftMargin=40,
            rightMargin=40
        )

        elements = []
        styles = getSampleStyleSheet()
        styles.add(ParagraphStyle(name='Centered', alignment=TA_CENTER))

        # Logo
        ruta_logo = os.path.join(current_app.root_path, "static/images/Reparar el pasado.png")
        if os.path.exists(ruta_logo):
            logo = Image(ruta_logo, width=80, height=80)
            logo.hAlign = 'CENTER'
            elements.append(logo)
            elements.append(Spacer(1, 8))

        # Nombre completo
        if victima:
            nombre_completo = f"{victima['nom_vic']} {victima['nom02_vict'] or ''} {victima['apellido_vict']} {victima['apellido02_vict'] or ''}".strip()
        else:
            nombre_completo = "Usuario desconocido"

        # Título y fecha
        titulo = Paragraph(f"Reporte de Peticiones del Usuario: <b>{nombre_completo}</b>", styles['Title'])
        elements.append(titulo)
        elements.append(Spacer(1, 10))
        fecha_texto = Paragraph(f"<b>Fecha de generación:</b> {datetime.now().strftime('%d/%m/%Y %H:%M:%S')}", styles['Centered'])
        elements.append(fecha_texto)
        elements.append(Spacer(1, 20))

        # Tabla
        encabezado = ["ID", "Asunto", "Descripción", "Estado", "Fecha de Registro"]
        filas = [encabezado]

        if not peticiones:
            filas.append(["—", "Sin registros", "—", "—", "—"])
        else:
            for p in peticiones:
                filas.append([
                    p["id_peticion"],
                    Paragraph(p["asunto_peticion"], ParagraphStyle(name="Asunto", fontSize=9, leading=11, alignment=TA_JUSTIFY)),
                    Paragraph(p["descripcion"], ParagraphStyle(name="Desc", fontSize=9, leading=11, alignment=TA_JUSTIFY)),
                    p["reg_estado"],
                    p["fec_creacion"].strftime("%d/%m/%Y") if p["fec_creacion"] else "—"
                ])

        tabla = Table(filas, colWidths=[40, 120, 210, 80, 100])
        tabla.setStyle(TableStyle([
            ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#0b2540')),
            ('TEXTCOLOR', (0, 0), (-1, 0), colors.white),
            ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
            ('FONTSIZE', (0, 0), (-1, 0), 10),
            ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
            ('VALIGN', (0, 0), (-1, -1), 'TOP'),
            ('GRID', (0, 0), (-1, -1), 0.8, colors.grey),
            ('ROWBACKGROUNDS', (0, 1), (-1, -1), [colors.whitesmoke, colors.lightgrey]),
        ]))
        elements.append(tabla)

        pdf.build(elements, onFirstPage=agregar_footer, onLaterPages=agregar_footer)
        buffer.seek(0)

        return send_file(
            buffer,
            as_attachment=True,
            download_name="reporte_peticiones.pdf",
            mimetype="application/pdf"
        )

    except Exception as e:
        print("❌ Error generando PDF de peticiones:", e)
        return "Error generando el reporte", 500
# -------------------------------------- # 
# INSERTAR MENSAJE EN EL FORO 
# -------------------------------------- # 
@app.route("/insert_foro", methods=["POST"])
def insert_foro():
    nom_foro = request.form.get("nombre") or "Anónimo"
    descripcion = request.form.get("mensaje")

    if not descripcion:
        return jsonify({"error": "Mensaje vacío"}), 400

    try:
        cursor = conexion.cursor()
        cursor.execute("""
            INSERT INTO foro_comunitario (nom_foro, descripcion, reg_estado)
            VALUES (%s, %s, 'ACTIVO')
        """, (nom_foro, descripcion))
        conexion.commit()
        cursor.close()

        #  Devolvemos el mensaje insertado para mostrarlo en el HTML sin recargar
        return jsonify({
            "nom_foro": nom_foro,
            "descripcion": descripcion
        })

    except Exception as e:
        print("❌ Error al insertar en foro:", e)
        return jsonify({"error": "No se pudo guardar el mensaje"}), 500
# -------------------------------------- #
# REGISTRO DE NUEVO USUARIO
# -------------------------------------- #
@app.route("/registro", methods=["POST"])
def registro():
    mDatos = request.form.to_dict()

    #  Validar todos los campos del formulario desde el archivo validaciones_login.py
    es_valido, mensaje = f_ValidarRegistro(mDatos)
    if not es_valido:
        return jsonify({"estado": "error", "mensaje": mensaje})

    vEmailNuevo = mDatos.get("vEmailNuevo")
    vNumIdentifi = mDatos.get("vNumIdentifi")

    #  Verificar si ya existe el usuario o identificación
    cursor = conexion.cursor()
    cursor.execute(
        "SELECT correo, num_doc FROM victima WHERE correo = %s OR num_doc = %s",
        (vEmailNuevo, vNumIdentifi)
    )
    if cursor.fetchone():
        cursor.close()
        return jsonify({"estado": "error", "mensaje": "El usuario o número de identificación ya está registrado."})

    #  Insertar nuevo usuario con contraseña encriptada
    qInsert = """
        INSERT INTO victima (
            nom_vic, nom02_vict, apellido_vict, apellido02_vict, 
            tipo_docu, num_doc, tipo_gen, tipo_rh, 
            fec_nac, telefono, direccion, correo, contrasena, reg_estado
        ) VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, 'ACTIVO')
    """

    mDatosInsert = (
        mDatos.get("vNombres01"),
        mDatos.get("vNombres02"),
        mDatos.get("vApellidos01"),
        mDatos.get("vApellidos02"),
        mDatos.get("vTipoDocument"),
        vNumIdentifi,
        mDatos.get("vGenero"),
        mDatos.get("vTipoRH"),
        mDatos.get("vFecNaci"),
        mDatos.get("vNumero"),
        mDatos.get("vDireccion"),
        vEmailNuevo,
        mDatos.get("vContraNueva"),
    )

    cursor.execute(qInsert, mDatosInsert)
    conexion.commit()
    cursor.close()

    return jsonify({"estado": "ok", "mensaje": "Usuario creado exitosamente. ¡Ya puedes iniciar sesión!"})

@app.route("/tipos_problema")
def tipos_problema():
    cursor = conexion.cursor(dictionary=True)
    cursor.execute("SELECT id_tipo_problema, nom_tipo_problema FROM  tipo_de_problema ORDER BY nom_tipo_problema")
    tipos = cursor.fetchall()
    cursor.close()
    return jsonify(tipos)

@app.route("/lista_victimas")
def lista_victimas():
    cursor = conexion.cursor(dictionary=True)
    cursor.execute("SELECT id_vic, nom_vic, nom02_vict, apellido_vict, apellido02_vict FROM victima")
    victimas = cursor.fetchall()
    cursor.close()
    return jsonify(victimas)

# -------------------------------------- #
# EJECUCIÓN DE LA APLICACIÓN
# -------------------------------------- #
if __name__ == '__main__':
    app.run(debug=True, port=5002)
