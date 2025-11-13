import reflex as rx
import asyncio
from util.notify import notify_component 
from modelo.producto import Producto

class CrudState(rx.State):
    productos: list[Producto] = []  
    data: dict
    estatus: str = ""

    @rx.event(background=True)
    async def get_all_productos(self): 
        data = [
            {"clave": "123", "descripcion": "Paleta",  "existencia": 10},
            {"clave": "456", "descripcion": "Dulce",   "existencia": 20},
            {"clave": "789", "descripcion": "Papitas", "existencia": 30},
        ]
        
        # convertir dict -> Producto
        productos = [Producto(**d) for d in data]
        async with self:
            self.productos = productos

    
    
    async def handleNotify(self):
        print("Dentro de manejador...")
        async with self:
            await asyncio.sleep(3)
            self.estatus=""
            print("Tiempo de mensaje transcurrido")

    def get_producto_clave(self):
        pass

    @rx.event(background=True)
    async def crear_producto(self, data:dict):
        async with self:
            print('Agregado producto a la BD...')



            #print('Datos recibidos:',data)
            self.estatus = "Producto registrado"
        await self.handleNotify()

    @rx.event(background=True)
    async def modificar_producto(self, data:dict):
        async with self:
            print('Modificando producto a la BD...')
            #print('Datos recibidos:',data)
            self.estatus = "Producto modificado"
        await self.handleNotify()


    @rx.event(background=True)
    async def eliminar_producto(self, clave: str):
        async with self:
            print('Eliminando producto a la BD...')
            #print('Datos recibidos:',data)
            self.estatus = "Producto eliminado"
        await self.handleNotify()    


def index() -> rx.Component:
    return rx.flex(
        rx.center(
        rx.heading('Catálogo de Productos',align='center'),
        )
    )


@rx.page(route='/crud',title='CRUD',on_load=CrudState.get_all_productos)
def crud() -> rx.Component:
    return rx.flex(
        rx.center(
        rx.heading('Productos',align='center'),
        rx.hstack( 
            buscar_producto_componente(),
            crear_dialogo_nuevo_producto(),
            justify='center',
            style={'margin-top':'30px'}
        ),
        tabla_productos(CrudState.productos),
        rx.cond(
              CrudState.estatus != "",
              notify_component(CrudState.estatus,'shield-alert','yellow')  
        ),
        direction='column',
        style={"width":"60vw","margin":"auto"}
        )
    )

def tabla_productos(lista_productos: list[Producto])->rx.Component:
    return rx.table.root(
        rx.table.header(
            rx.table.row(
                rx.table.column_header_cell('Clave'),
                rx.table.column_header_cell('Descripción'),
                rx.table.column_header_cell('Existencia'),
                rx.table.column_header_cell('Acción'),
            )
        ),
        rx.table.body(
            rx.foreach(lista_productos,fila_tabla)
        )
    )

def fila_tabla(producto: Producto) -> rx.Component:
    return rx.table.row(
        rx.table.cell(producto.clave),
        rx.table.cell(producto.descripcion),
        rx.table.cell(producto.existencia),
        rx.table.cell(rx.hstack(
            crear_dialogo_modificar_producto(producto.clave),
            crear_dialogo_eliminar_producto(producto.clave),
        )
       )
    )

def buscar_producto_componente()->rx.Component:
    return rx.hstack(
        rx.input(placeholder="Clave del producto"),
        rx.button("Buscar producto",on_click=CrudState.get_producto_clave)
    )


#Creación de un cuadro de diálogo
def crear_dialogo_nuevo_producto() -> rx.Component:
    return rx.dialog.root(
        rx.dialog.trigger(rx.button('Crear producto')),
        rx.dialog.content(
            rx.flex(
                rx.dialog.title('Crear producto'),
                formulario_crear_producto(),
                justify='center',
                align='center',
                direction='column',
            ),
            rx.flex(
                rx.dialog.close(rx.button('Cancelar',color_scheme='gray',variant='soft')
                ),
                spacing='3',
                margin_top='16px',
                justify='end',
            ),
            style={'width':'300px'}
        ),
     )

def crear_dialogo_modificar_producto(clave: str) -> rx.Component:
    return rx.dialog.root(
        rx.dialog.trigger(rx.button(rx.icon('pencil'))),
        rx.dialog.content(
            rx.flex(
                rx.dialog.title('Modificar producto'),
                formulario_modificar_producto(),
                justify='center',
                align='center',
                direction='column',
            ),
            rx.flex(
                rx.dialog.close(rx.button('Cancelar',color_scheme='gray',variant='soft')
                ),
                spacing='3',
                margin_top='16px',
                justify='end',
            ),
            style={'width':'300px'}
        ),
     )


def formulario_crear_producto() -> rx.Component:
        return rx.form(
            rx.vstack(
                rx.input(placeholder='Clave',name='clave'),
                rx.input(placeholder='Descripción',name='descripcion'),
                rx.input(placeholder='Existencia',name='existencia'),
                rx.dialog.close(rx.button('Guardar',type='submit')
            ),
          ),on_submit=CrudState.crear_producto,
        )

def formulario_modificar_producto() -> rx.Component:
        return rx.form(
            rx.vstack(
                rx.input(placeholder='Clave',name='clave'),
                rx.input(placeholder='Descripción',name='descripcion'),
                rx.input(placeholder='Existencia',name='existencia'),
                rx.dialog.close(rx.button('Modificar',type='submit')
            ),
          ),on_submit=CrudState.modificar_producto,
        )

def crear_dialogo_eliminar_producto(clave: str) -> rx.Component:
    return rx.dialog.root(
        rx.dialog.trigger(rx.button(rx.icon('trash-2'),color_scheme='red')),
        rx.dialog.content(
            rx.flex(
                rx.dialog.title('Eliminar producto'),
                rx.dialog.description("El producto será eliminado ¿Desea continuar?"),
                justify='center',
                align='center',
                direction='column',
            ),
            rx.flex(
                rx.dialog.close(rx.button('Cancelar',color_scheme='gray',variant='soft')
                ),
                rx.dialog.close(rx.button('Confirmar',
                                          on_click=CrudState.eliminar_producto(clave),
                                          color_scheme='gray',variant='soft'),
                ),
                spacing='3',
                margin_top='16px',
                justify='end',
            ),
            style={'width':'300px'}
        ),
     )


app = rx.App()
app.add_page(index)