from datetime import datetime

class EstructuraDatosUsuario:
    def __init__(self, tipo_doc, doc, nombre, edad, estrato, atencion, copago, fecha=None):
        self.tipo_doc = tipo_doc
        self.doc = doc
        self.nombre = nombre
        self.edad = edad
        self.estrato = estrato
        self.atencion = atencion
        self.copago = copago
        self.fecha = fecha or datetime.now().strftime("%Y-%m-%d")

    def to_dict(self):
        return {
            "tipo_doc": self.tipo_doc,
            "doc": self.doc,
            "nombre": self.nombre,
            "edad": self.edad,
            "estrato": self.estrato,
            "atencion": self.atencion,
            "copago": self.copago,
            "fecha": self.fecha
        }
