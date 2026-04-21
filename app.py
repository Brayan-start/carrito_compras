from flask import Flask, render_template, request, session, redirect, url_for, make_response, flash
import json

app = Flask(__name__)
app.secret_key = 'clave_secreta_para_sesion_123'

# Lista de productos de ejemplo
PRODUCTOS = [
    {"id": 1, "nombre": "Teclado Mecánico RGB", "precio": 45.50, "imagen": "https://images.unsplash.com/photo-1511467687858-23d96c32e4ae?w=300"},
    {"id": 2, "nombre": "Mouse Gamer Ergonómico", "precio": 25.00, "imagen": "https://images.unsplash.com/photo-1527443224154-c4a3942d3acf?w=300"},
    {"id": 3, "nombre": "Monitor 27\" 4K", "precio": 299.99, "imagen": "https://images.unsplash.com/photo-1527443224154-c4a3942d3acf?w=300"},
    {"id": 4, "nombre": "Audífonos Inalámbricos", "precio": 89.90, "imagen": "https://images.unsplash.com/photo-1505740420928-5e560c06d30e?w=300"},
]

@app.route('/')
def index():
    # Asegurar que el carrito existe en la sesión
    if 'carrito' not in session:
        session['carrito'] = []
    
    # Calcular total
    total = sum(item['precio'] for item in session['carrito'])
    return render_template('index.html', productos=PRODUCTOS, carrito=session['carrito'], total=total)

@app.route('/agregar/<int:producto_id>')
def agregar(producto_id):
    producto = next((p for p in PRODUCTOS if p['id'] == producto_id), None)
    if producto:
        carrito = session.get('carrito', [])
        carrito.append(producto)
        session['carrito'] = carrito
        flash(f"{producto['nombre']} agregado al carrito", "success")
    return redirect(url_for('index'))

@app.route('/limpiar_carrito')
def limpiar_carrito():
    session['carrito'] = []
    flash("Carrito vaciado correctamente", "info")
    return redirect(url_for('index'))

# Rutas para Sesiones
@app.route('/ver_sesion')
def ver_sesion():
    datos = dict(session)
    flash(f"Datos de sesión actuales: {json.dumps(datos)}", "info")
    return redirect(url_for('index'))

@app.route('/limpiar_sesion')
def limpiar_sesion():
    session.clear()
    flash("Sesión eliminada completamente", "warning")
    return redirect(url_for('index'))

# Rutas para Cookies
@app.route('/guardar_cookies')
def guardar_cookies():
    carrito = session.get('carrito', [])
    resp = make_response(redirect(url_for('index')))
    # Guardamos el carrito como JSON en una cookie por 30 días
    resp.set_cookie('carrito_cookie', json.dumps(carrito), max_age=30*24*60*60)
    flash("Carrito guardado en Cookies", "success")
    return resp

@app.route('/recuperar_cookies')
def recuperar_cookies():
    carrito_cookie = request.cookies.get('carrito_cookie')
    if carrito_cookie:
        session['carrito'] = json.loads(carrito_cookie)
        flash("Carrito recuperado desde Cookies", "success")
    else:
        flash("No se encontraron cookies del carrito", "danger")
    return redirect(url_for('index'))

@app.route('/eliminar_cookies')
def eliminar_cookies():
    resp = make_response(redirect(url_for('index')))
    resp.delete_cookie('carrito_cookie')
    flash("Cookies del carrito eliminadas", "warning")
    return resp

if __name__ == '__main__':
    app.run(debug=True)
