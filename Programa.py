from flask import Flask, render_template, request, redirect, url_for
from db import db
from Mascota import Mascota

class Programa:

    def __init__(self):
        self.app = Flask(__name__)
        self.app.config['SQLALCHEMY_DATABASE_URI'] = "sqlite:///mascotas.sqlite3"
        db.init_app(self.app)

        # Rutas
        self.app.add_url_rule('/', view_func=self.mostrarMascotas)
        self.app.add_url_rule('/nueva', view_func=self.agregarMascota, methods=["GET", "POST"])

        # Crear la base de datos
        with self.app.app_context():
            db.create_all()

        # Iniciar servidor
        self.app.run(debug=True)

    def mostrarMascotas(self):
        # Mostrar todas las mascotas registradas
        mascotas = Mascota.query.all()
        return render_template('mostrarMascotas.html', mascotas=mascotas)

    def agregarMascota(self):
        # Formulario para registrar una nueva mascota
        if request.method == "POST":
            nombre = request.form["nombre"]
            especie = request.form["especie"]
            edad = request.form["edad"]
            dueño = request.form["dueño"]

            nuevaMascota = Mascota(nombre, especie, edad, dueño)

            db.session.add(nuevaMascota)
            db.session.commit()

            return redirect(url_for('mostrarMascotas'))

        return render_template('nuevaMascota.html')


miPrograma = Programa()
