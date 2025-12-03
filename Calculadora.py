import tkinter as tk
from tkinter import ttk

ventana = tk.Tk()
ventana.title("CALCULADORA")
ventana.config(width=350, height=250)

expresion_actual = tk.StringVar()

def presionar_boton(valor):
    current_text = expresion_actual.get()
    if valor == '.' and '.' in current_text.split()[-1]:
        return
    expresion_actual.set(current_text + str(valor))
    

def limpiar_pantalla():
    expresion_actual.set("")

def borrar_ultimo():
    current_text = expresion_actual.get()
    expresion_actual.set(current_text[:-1])

def cambiar_signo():
    try:
        current_value = expresion_actual.get()
        if current_value:
            new_value = str(float(current_value))* -1
            expresion_actual.set(new_value)
    except ValueError:
            pass

def calcular_resultado():
    try:
          # obtener la expresion
          expresion = expresion_actual.get()
          resultado = str(eval(expresion))

          # mostrar expresion
          expresion_actual.set(resultado)
    except ZeroDivisionError:
         # manejar la divison por cero
         expresion_actual.set("Error: Div/0")
    except:
         # manejar otros errores (sintaxis incompleta o incorrecta)
         expresion_actual.set("Error")
            


        


caja_calculo = ttk.Entry(textvariable=expresion_actual)
caja_calculo.place(x = 10, width=320, height=35)

boton_ce = ttk.Button(text="CE", command=limpiar_pantalla)
boton_ce.place(x = 10 , y = 40)

boton_del = ttk.Button(text="DEL", command=borrar_ultimo)
boton_del.place(x=90, y = 40)

boton_porcetaje = ttk.Button(text="1/x", command=lambda: presionar_boton('1/x'))
boton_porcetaje.place(x =170, y = 40)

boton_dividir = ttk.Button(text="/", command=lambda: presionar_boton('/'))
boton_dividir.place(x=250, y= 40)

boton_siente = ttk.Button(text="7", command=lambda: presionar_boton('7'))
boton_siente.place(x = 10, y = 80)

boton_ocho = ttk.Button(text="8", command=lambda: presionar_boton('8'))
boton_ocho.place(x = 90, y = 80)

boton_nueve = ttk.Button(text="9", command=lambda: presionar_boton('9'))
boton_nueve.place(x=170, y=80)

boton_multiplicar = ttk.Button(text="*", command=lambda: presionar_boton('*'))
boton_multiplicar.place(x=250, y=80)

boton_cuatro = ttk.Button(text="4", command=lambda: presionar_boton('4'))
boton_cuatro.place(x= 10, y=120)

boton_cinco = ttk.Button(text="5", command=lambda: presionar_boton('5'))
boton_cinco.place(x= 90, y=120)

boton_seis = ttk.Button(text="6", command=lambda: presionar_boton('6'))
boton_seis.place(x= 170, y=120)

boton_restar = ttk.Button(text="-", command=lambda: presionar_boton('-'))
boton_restar.place(x=250, y= 120)

boton_uno = ttk.Button(text="1", command=lambda: presionar_boton('1'))
boton_uno.place(x=10, y=160)

boton_dos = ttk.Button(text="2",command=lambda: presionar_boton('2'))
boton_dos.place(x=90, y = 160)

boton_tres = ttk.Button(text="3", command=lambda: presionar_boton('3'))
boton_tres.place(x=170, y=160)

boton_sumar = ttk.Button(text="+",command=lambda: presionar_boton('+'))
boton_sumar.place(x=250, y=160)

boton_mas_menos = ttk.Button(text="+/-", command=lambda: presionar_boton('+/-'))
boton_mas_menos.place(x=10, y=200)

boton_cero = ttk.Button(text="0",command=lambda: presionar_boton('0'))
boton_cero.place(x=90, y=200)

boton_punto = ttk.Button(text=".",command=lambda: presionar_boton('.'))
boton_punto.place(x=170, y=200)

boton_igual = ttk.Button(text="=", command=calcular_resultado)
boton_igual.place(x=250, y=200 )

ventana.mainloop()