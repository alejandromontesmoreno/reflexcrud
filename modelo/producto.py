import reflex as rx

class Producto(rx.Model, table=False):
        clave: str
        descripcion: str
        existencia: int