#Importamos todo lo necesario para la aplicación
from kivy.app import App #Necesario para cualquier aplicación de Kivy
from kivy.uix.screenmanager import ScreenManager, Screen #Necesario para manejar múltiples pantallas
from kivy.uix.boxlayout import BoxLayout #Necesario para organizar los widgets en un diseño de caja
from kivy.uix.label import Label #Necesario para mostrar texto en la pantalla
from kivy.uix.button import Button #Necesario para crear botones interactivos
from kivy.uix.textinput import TextInput #Necesario para permitir la entrada de texto por parte del usuario
from kivy.core.window import Window #Necesario para manejar la ventana de la aplicación
from kivy.uix.scrollview import ScrollView #Necesario para permitir el desplazamiento de contenido en la pantalla
from instructions import txt_instruction, txt_test1, txt_test2, txt_test3, txt_sits #Importamos los textos de las instrucciones y pruebas desde el archivo instructions.py
from ruffier import test #Importamos la función test desde el archivo ruffier.py para calcular el índice de Ruffier y obtener los resultados

age = 20
name = "Usuario"

p1, p2, p3 = 0, 0, 0
class InstrScr(Screen):
  def __init__(self, **kwargs):
      super().__init__(**kwargs)
      instr = Label(text=txt_instruction)
      lbl1 = Label(text='Ingresar el nombre:', halign="right")
      self.in_name = TextInput(text="Usuario", multiline=False)
      lbl2 = Label(text='Ingresar la edad:', halign='right')
      self.in_age = TextInput(text='24', multiline=False)
      ##self.btn = Button(text='Inicio', size_hint=(0.3, 0.2), pos_hint={'center_x': 0.5})
      self.btn = Button(
        text='Inicio',
        size_hint=(0.3, 0.2),
        pos_hint={'center_x': 0.5},
        background_normal='',           # Quita la textura gris por defecto
        background_color=(0.2, 0.6, 0.2, 1), # Color de fondo en formato RGBA (Azul)
        color=(1, 1, 1, 1)              # Color del texto (Blanco)
)
      self.btn.on_press = self.next
      line1 = BoxLayout(size_hint=(0.8, None), height='30sp')
      line2 = BoxLayout(size_hint=(0.8, None), height='30sp')
      line1.add_widget(lbl1)
      line1.add_widget(self.in_name)
      line2.add_widget(lbl2)
      line2.add_widget(self.in_age)
      outer = BoxLayout(orientation='vertical', padding=8, spacing=8)
      outer.add_widget(instr)
      outer.add_widget(line1)
      outer.add_widget(line2)
      outer.add_widget(self.btn)
      self.add_widget(outer)

  def next(self):
          global name
          name = self.in_name.text
          self.manager.current = 'pulse1'
class PulseScr(Screen):
  def __init__(self, **kwargs):
      super().__init__(**kwargs)
    
      instr = Label(text=txt_test1)
    
      line = BoxLayout(size_hint=(0.8, None), height='30sp')
      lbl_result = Label(text='Ingresar el resultado:', halign='right')
      self.in_result = TextInput(text='0', multiline=False)
    
      line.add_widget(lbl_result)
      line.add_widget(self.in_result)
      self.btn = Button(text='Siguiente', size_hint=(0.3, 0.2), pos_hint={'center_x': 0.5})
      self.btn.on_press = self.next
      outer = BoxLayout(orientation='vertical', padding=8, spacing=8)
      outer.add_widget(instr)
      outer.add_widget(line)
      outer.add_widget(self.btn)
      self.add_widget(outer)
      
  def next(self):
      global p1
      p1 = int(self.in_result.text)
      self.manager.current = 'sits'
class CheckSits(Screen):
  def __init__(self, **kwargs):
      super().__init__(**kwargs)
      instr = Label(text=txt_sits)
      self.btn = Button(text='Siguiente', size_hint=(0.3, 0.2), pos_hint={'center_x': 0.5})
      self.btn.on_press = self.next
      outer = BoxLayout(orientation='vertical', padding=8, spacing=8)
      outer.add_widget(instr)
      outer.add_widget(self.btn)
      self.add_widget(outer)
  def next(self):
      self.manager.current = 'pulse2'
class PulseScr2(Screen):
  def __init__(self, **kwargs):
      super().__init__(**kwargs)
      instr = Label(text=txt_test3)
      line1 = BoxLayout(size_hint=(0.8, None), height='30sp')
      lbl_result1 = Label(text='Resultado:', halign='right')
      self.in_result1 = TextInput(text='0', multiline=False)
      line1.add_widget(lbl_result1)
      line1.add_widget(self.in_result1)
      line2 = BoxLayout(size_hint=(0.8, None), height='30sp')
      lbl_result2 = Label(text='Resultado después de descanso:', halign='right')
      self.in_result2 = TextInput(text='0', multiline=False)
      line2.add_widget(lbl_result2)
      line2.add_widget(self.in_result2)
      self.btn = Button(text='Finalizar', size_hint=(0.3, 0.2), pos_hint={'center_x': 0.5})
      self.btn.on_press = self.next
      outer = BoxLayout(orientation='vertical', padding=8, spacing=8)
      outer.add_widget(instr)
      outer.add_widget(line1)
      outer.add_widget(line2)
      outer.add_widget(self.btn)
      self.add_widget(outer)
  def next(self):
      global p2, p3
      p2 = int(self.in_result1.text)
      p3 = int(self.in_result2.text)
      self.manager.current = 'result'
class Result(Screen):
  def __init__(self, **kwargs):
      super().__init__(**kwargs)
      self.outer = BoxLayout(orientation='vertical', padding=8, spacing=8)
      self.instr = Label(text = '')
      self.outer.add_widget(self.instr)
      self.add_widget(self.outer)
      self.on_enter = self.before
  def before(self):
      global name
      self.instr.text = name + '\n' + test(p1, p2, p3, age)
class HeartCheck(App):
  def build(self):
      sm = ScreenManager()
      sm.add_widget(InstrScr(name='instr'))
      sm.add_widget(PulseScr(name='pulse1'))
      sm.add_widget(CheckSits(name='sits'))
      sm.add_widget(PulseScr2(name='pulse2'))
      sm.add_widget(Result(name='result'))
      return sm
app = HeartCheck()
app.run()
