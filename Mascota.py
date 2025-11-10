from db import db

class Mascota(db.Model):

    __tablename__ = 'mascota'

    id = db.Column(db.Integer, primary_key=True)
    nombre = db.Column(db.String(50))
    especie = db.Column(db.String(30))
    edad = db.Column(db.Integer)
    dueño = db.Column(db.String(50))

    def __init__(self, nombre, especie, edad, dueño):
        self.nombre = nombre
        self.especie = especie
        self.edad = edad
        self.dueño = dueño