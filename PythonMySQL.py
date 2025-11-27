import tkinter as tk

#Importar los modulos restantes de tkinter
from tkinter import *
from tkinter import messagebox
from tkinter import ttk

from Clientes import *
from Conexion import *

class FormularioClientes:
    
    global base
    base = None
    
    global textBoxId
    textBoxId = None
    
    global textBoxNombres
    textBoxNombres = None
    
    global textBoxApellidos
    textBoxApellidos = None
    
    global groupBox
    groupBox = None
    
    global tree
    tree = None
    
    global combo
    combo = None

    
def Formulario():
        global base
        global groupBox
        global textBoxId
        global textBoxNombres
        global textBoxApellidos
        global combo
        global tree
        
        try:
            base = Tk()
            base.geometry("12000x300")
            base.title("Formulario de Clientes")
            
            groupBox = LabelFrame(base,text="Datos Personales", padx=5,pady=5)
            groupBox.grid(row=0,column=0,padx=10, pady=10)
            
            labelId= Label(groupBox, text="Id", width=12, font=("arial",12)).grid(row=0, column=0)
            textBoxId= Entry(groupBox)
            textBoxId.grid(row=0, column=1)
            
            labelNombres= Label(groupBox, text="Nombres", width=12, font=("arial",12)).grid(row=1, column=0)
            textBoxNombres= Entry(groupBox)
            textBoxNombres.grid(row=1, column=1)
            
            labelApellidos= Label(groupBox, text="Apellidos", width=12, font=("arial",12)).grid(row=2, column=0)
            textBoxApellidos= Entry(groupBox)
            textBoxApellidos.grid(row=2, column=1)
            
            labelSexo= Label(groupBox, text="Sexo", width=12, font=("arial",12)).grid(row=3, column=0)
            seleccionSexo= tk.StringVar()
            combo = ttk.Combobox(groupBox,values=["Maculino", "Femenino"], textvariable=seleccionSexo)
            combo.grid(row=3, column=1)
            
            Button(groupBox,text="Guardar", width=10, command=guardarRegistro).grid(row=4, column=0)
            Button(groupBox,text="Modificar", width=10, command=modificarRegistro).grid(row=4, column=1)
            Button(groupBox,text="Eliminar", width=10, command=eliminarRegistro).grid(row=4, column=2)
            
            groupBox = LabelFrame(base,text="Lista del Personal", padx=5, pady=5,)
            groupBox.grid(row=0, column=1,padx=5,pady=5)
            
            
            #Crear un treeview, la lista
            #Configurar las columnas
            
            tree= ttk.Treeview(groupBox, columns=("Id", "Nombres", "Apellidos", "Sexo"),show="headings",height=5,)
            tree.column("# 1", anchor=CENTER)
            tree.heading("# 1", text="Id")
            tree.column("# 2", anchor=CENTER)
            tree.heading("# 2", text="Nombres")
            tree.column("# 3", anchor=CENTER)
            tree.heading("# 3", text="Apellidos")
            tree.column("# 4", anchor=CENTER)
            tree.heading("# 4", text="Sexo")
            
            #agregar los datos a la tabla y mostrar la tabla
            
            for row in Clientes.mostrarClientes():
                tree.insert("","end",values=row)
            
            #ejecutar la funcion  al hacer click y mostrar los datos
            tree.bind("<<TreeviewSelect>>", seleccionarRegistro)
            
            tree.pack()
            
            
            base.mainloop()
        except ValueError as error:
            print("Error al mostrar la interfaz:".format(error))
            
def guardarRegistro():
        global textBoxNombres, textBoxApellidos, combo, groupBox
        
        try:
            if textBoxNombres is None or textBoxApellidos is None or combo is None:
                print("Los wwidgets no estan inicializados")
                return 
            nombres = textBoxNombres.get()
            apellidos = textBoxApellidos.get()
            sexo = combo.get()
            
            Clientes.IngresarClientes(nombres,apellidos,sexo)
            
            messagebox.showinfo("Informacion", "Los datos fueron guardados")

            actualizarTreeView()
        
        
            #limpiar los campos
            
            textBoxNombres.delete(0,END)
            textBoxApellidos.delete(0,END)
        except ValueError as error:
            print("Error al ingresar los datos".format(error))

def actualizarTreeView():
    global tree
    
    try:
        #borrar los elementos del tree
        tree.delete(*tree.get_children())
        
        #obtener nuevos datos
        datos = Clientes.mostrarClientes()
        
        #Insertar los nuevos datos del treeview
        for row in Clientes.mostrarClientes():
            tree.insert("","end",values=row)
    except ValueError as error:
        print("Error al actualizar tabla".format(error))
            
def seleccionarRegistro(event):
    try:
        #obtener el id del elemento
        itemSeleccion= tree.focus()
        
        if itemSeleccion:
            #obtener valores por columna
            values = tree.item(itemSeleccion)["values"]
        
            #establecer los valores de los widgets
            textBoxId.delete(0,END)   
            textBoxId.insert(0,values[0])    
            
            textBoxNombres.delete(0,END)   
            textBoxNombres.insert(0,values[1])     
            
            textBoxApellidos.delete(0,END)   
            textBoxApellidos.insert(0,values[2])  
            
            combo.set(values[3])    
    except ValueError as error:
         print("Error al seleccionar registro {}".format(error))
def modificarRegistro():
        global textBoxId, textBoxNombres, textBoxApellidos, combo, groupBox
        
        try:
            if textBoxId is None or textBoxNombres is None or textBoxApellidos is None or combo is None:
                print("Los wwidgets no estan inicializados")
                return 
            idUsuario = textBoxId.get()
            nombres = textBoxNombres.get()
            apellidos = textBoxApellidos.get()
            sexo = combo.get()
            
            Clientes.modificarClientes(idUsuario,nombres,apellidos,sexo)
            
            messagebox.showinfo("Informacion", "Los datos fueron actualizados")

            actualizarTreeView()
        
        
            #limpiar los campos
            textBoxId.delete(0,END)
            textBoxNombres.delete(0,END)
            textBoxApellidos.delete(0,END)
        except ValueError as error:
            print("Error al actualizar los datos".format(error))   

def eliminarRegistro():
        global textBoxId, textBoxNombres, textBoxApellidos
        
        try:
            if textBoxId is None:
                print("Los wwidgets no estan inicializados")
                return 
            idUsuario = textBoxId.get()

            
            Clientes.EliminarClientes(idUsuario)
            
            messagebox.showinfo("Informacion", "Los datos fueron eliminados")

            actualizarTreeView()
        
        
            #limpiar los campos
            textBoxId.delete(0,END)
            textBoxNombres.delete(0,END)
            textBoxApellidos.delete(0,END)
        except ValueError as error:
            print("Error aleliminar los datos".format(error)) 
Formulario()