# Created by ARK_Andries Rismart Khumalo
from kivy.app import App
from kivy.uix.screenmanager import ScreenManager, Screen
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.button import Button
from kivy.uix.textinput import TextInput
from kivy.uix.scrollview import ScrollView
import io, sys
try:
    from plyer import tts
except:
    tts = None
CREATOR = "Created by ARK - Andries Rismart Khumalo"
NARRATOR_ON = True
def speak(text):
    if not NARRATOR_ON:
        return
    clean = text.replace("\n", ". ")
    print("NARRATOR:", clean)
    if tts:
        try:
            tts.speak(clean)
        except Exception as e:
            print("TTS error:", e)
LESSONS = [
("1. print()", "Definition: print() displays output on screen.\nAnalogy: Python's mouth, it talks to you.", 'print("Hello Andries")\nprint("ARK")', ""),
("2. input()", "Definition: input() waits for user typing and returns it as str.\nAnalogy: Python's ears, it listens.", 'name = input("What is your name? ")\nprint("Hello", name)', "Andries"),
("3. Variables", "Definition: A variable is a named container in memory.\nAnalogy: Labelled box. age box has 16 inside.", 'name = "Andries"\nage = 16\nprint(name)\nprint(age)', ""),
("4. Types", "Definition: Type is kind of data.\nstr=text, int=whole number, float=decimal, bool=True/False\nAnalogy: Water, juice, petrol look same, use is different.\ninput() always gives str, convert with int().", 'print(type("Andries"))\nprint(type(16))\nprint(type(16.5))\nage = int(input("Age: "))\nprint(age + 1)', "16"),
("5. Numbers and Maths", "Definition: Operators do maths. + - * / // % **\nAnalogy: Calculator buttons.\n// = divide no decimal, % = remainder, ** = power.", 'a = 10\nb = 3\nprint(a + b)\nprint(a - b)\nprint(a * b)\nprint(a / b)\nprint(a // b)\nprint(a % b)\nprint(a ** b)', ""),
("6. Strings", "Definition: String is text in quotes. You can join, repeat, slice, upper/lower.\nAnalogy: Beads on a string, each letter is a bead. First bead is index 0.", 'name = "Andries"\nprint(name.upper())\nprint(name.lower())\nprint(len(name))\nprint(name[0])\nprint("Hello " + name)\nprint(f"I am {name}")', ""),
("7. If / Else", "Definition: if runs code only when condition is True. elif = else if.\nAnalogy: Security guard. If 18+, enter. Else, no.", 'age = int(input("Age: "))\nif age >= 18:\n    print("You can apply")\nelif age >= 13:\n    print("Teenager")\nelse:\n    print("Child")', "16"),
("8. Loops - for and while", "Definition: Loop repeats code. for = known times. while = until condition false.\nAnalogy: for = 10 push-ups counted. while = run until tired.", 'for i in range(1, 6):\n    print("Push-up", i)\n\ncount = 3\nwhile count > 0:\n    print(count)\n    count = count - 1\nprint("Go!")', ""),
("9. Lists", "Definition: List stores many values in order in [ ].\nAnalogy: Shopping list in one bag. First item index 0.", 'subjects = ["Maths", "Physics", "English"]\nprint(subjects)\nprint(subjects[0])\nsubjects.append("Python")\nprint(subjects)\nfor s in subjects:\n    print(s)', ""),
("10. Dictionaries", "Definition: Dictionary stores key: value pairs in { }.\nAnalogy: Real dictionary. Word is key, meaning is value.", 'learner = {"name": "Andries", "age": 16, "grade": 10}\nprint(learner["name"])\nprint(learner["age"])\nlearner["school"] = "My School"\nprint(learner)', ""),
("11. Functions", "Definition: Function is reusable block of code with def. return sends answer back.\nAnalogy: Machine. Put bread in, toast comes out. Use many times.", 'def greet(name):\n    return "Hello " + name\n\ndef add(a, b):\n    return a + b\n\nprint(greet("Andries"))\nprint(add(10, 5))', ""),
("12. Errors and Try/Except", "Definition: try runs risky code, except catches error so app does not crash.\nAnalogy: Safety net under a walker.", 'try:\n    age = int(input("Age: "))\n    print("Next year", age + 1)\nexcept:\n    print("Error: type a number only")', "sixteen"),
("13. Files", "Definition: File saves data after app closes. w=write, r=read, a=add.\nAnalogy: Notebook. Write today, read tomorrow.", 'with open("ark_note.txt", "w") as f:\n    f.write("Created by ARK")\n\nwith open("ark_note.txt", "r") as f:\n    print(f.read())', ""),
("14. Classes / OOP", "Definition: Class is blueprint, object is real thing made from it.\nAnalogy: House plan is class, real house is object.", 'class Learner:\n    def __init__(self, name, age):\n        self.name = name\n        self.age = age\n    def introduce(self):\n        print(f"I am {self.name}, {self.age}")\n\nme = Learner("Andries", 16)\nme.introduce()', ""),
("15. Final Project - Quiz", "Definition: Project joins input, if, variables, score.\nAnalogy: All tools together build one house.", 'score = 0\nanswer = input("2 + 2 = ? ")\nif answer == "4":\n    print("Correct")\n    score = score + 1\nelse:\n    print("Wrong, answer is 4")\nprint("Score:", score, "/1")', "4"),
]
def footer(box):
    box.add_widget(Label(text=CREATOR, font_size=13, size_hint_y=None, height=30))
def back_btn(screen, target="home", text="← BACK TO HOME"):
    btn = Button(text=text, size_hint_y=None, height=52, background_color=(0.8, 0.2, 0.2, 1))
    btn.bind(on_press=lambda b: setattr(screen.manager, "current", target))
    return btn
def narrator_btn(box, get_text):
    btn = Button(text="NARRATOR - Read This Screen", size_hint_y=None, height=52, background_color=(0.2, 0.2, 0.8, 1))
    btn.bind(on_press=lambda b: speak(get_text()))
    box.add_widget(btn)
class Home(Screen):
    def __init__(self, **kw):
        super().__init__(**kw)
        box = BoxLayout(orientation="vertical", padding=16, spacing=10)
        box.add_widget(Label(text="ARK PYTHON COURSE", font_size=28, bold=True, size_hint_y=None, height=50))
        box.add_widget(Label(text="Full Course - Learn. Code. Run.", size_hint_y=None, height=30))
        scroll = ScrollView()
        inner = BoxLayout(orientation="vertical", spacing=9, size_hint_y=None)
        inner.bind(minimum_height=inner.setter("height"))
        for lesson in LESSONS:
            btn = Button(text=lesson[0], size_hint_y=None, height=52)
            btn.bind(on_press=lambda b, l=lesson: self.open_lesson(l))
            inner.add_widget(btn)
        compiler = Button(text="PYTHON COMPILER", size_hint_y=None, height=55, background_color=(0, 0.6, 0, 1))
        compiler.bind(on_press=lambda b: setattr(self.manager, "current", "compiler"))
        inner.add_widget(compiler)
        settings = Button(text="SETTINGS - Narrator ON/OFF", size_hint_y=None, height=55)
        settings.bind(on_press=lambda b: setattr(self.manager, "current", "settings"))
        inner.add_widget(settings)
        scroll.add_widget(inner)
        box.add_widget(scroll)
        narrator_btn(box, lambda: "ARK Python Course. Full course. Tap a lesson to learn. " + CREATOR)
        footer(box)
        self.add_widget(box)
    def open_lesson(self, lesson):
        page = self.manager.get_screen("lesson")
        page.set_lesson(lesson)
        self.manager.current = "lesson"
        speak(lesson[0] + ". " + lesson[1])
class Lesson(Screen):
    def __init__(self, **kw):
        super().__init__(**kw)
        self.lesson = None
        box = BoxLayout(orientation="vertical", padding=16, spacing=10)
        box.add_widget(back_btn(self))
        self.title = Label(text="", font_size=26, bold=True, size_hint_y=None, height=45)
        box.add_widget(self.title)
        scroll = ScrollView()
        self.body = Label(text="", valign="top", halign="left")
        self.body.bind(size=lambda s, v: setattr(s, "text_size", v))
        scroll.add_widget(self.body)
        box.add_widget(scroll)
        narrator_btn(box, lambda: self.title.text + ". " + self.body.text)
        try_btn = Button(text="TRY THIS CODE IN COMPILER", size_hint_y=None, height=58, background_color=(0, 0.6, 0, 1))
        try_btn.bind(on_press=self.try_code)
        box.add_widget(try_btn)
        box.add_widget(back_btn(self))
        footer(box)
        self.add_widget(box)
    def set_lesson(self, lesson):
        self.lesson = lesson
        self.title.text = lesson[0]
        self.body.text = lesson[1] + "\n\nEXAMPLE CODE:\n" + lesson[2] + ("\n\nEXAMPLE INPUT:\n" + lesson[3] if lesson[3] else "")
    def try_code(self, btn):
        compiler = self.manager.get_screen("compiler")
        compiler.code.text = self.lesson[2]
        compiler.inp.text = self.lesson[3]
        compiler.out.text = ""
        self.manager.current = "compiler"
        speak("Compiler. Press run to see output.")
class Compiler(Screen):
    def __init__(self, **kw):
        super().__init__(**kw)
        box = BoxLayout(orientation="vertical", padding=14, spacing=8)
        box.add_widget(back_btn(self))
        box.add_widget(Label(text="Python Compiler", font_size=24, bold=True, size_hint_y=None, height=40))
        box.add_widget(Label(text="CODE", size_hint_y=None, height=24))
        self.code = TextInput(text='print("Hello Andries")', multiline=True, size_hint_y=0.32)
        box.add_widget(self.code)
        box.add_widget(Label(text="INPUT - one answer per line", size_hint_y=None, height=24))
        self.inp = TextInput(text="", multiline=True, size_hint_y=0.14)
        box.add_widget(self.inp)
        run = Button(text="RUN CODE", size_hint_y=None, height=55, background_color=(0, 0.6, 0, 1))
        run.bind(on_press=self.run_code)
        box.add_widget(run)
        box.add_widget(Label(text="OUTPUT", size_hint_y=None, height=24))
        self.out = TextInput(text="", readonly=True, multiline=True, size_hint_y=0.22)
        box.add_widget(self.out)
        narrator_btn(box, lambda: "Output. " + (self.out.text if self.out.text else "No output yet. Press run."))
        box.add_widget(back_btn(self))
        footer(box)
        self.add_widget(box)
    def run_code(self, btn):
        old_in, old_out = sys.stdin, sys.stdout
        sys.stdin = io.StringIO(self.inp.text)
        sys.stdout = io.StringIO()
        try:
            exec(self.code.text, {})
            result = sys.stdout.getvalue()
        except Exception as e:
            result = "ERROR: " + str(e)
        finally:
            sys.stdin, sys.stdout = old_in, old_out
        self.out.text = result
        speak("Output. " + result)
class Settings(Screen):
    def __init__(self, **kw):
        super().__init__(**kw)
        box = BoxLayout(orientation="vertical", padding=18, spacing=12)
        box.add_widget(back_btn(self))
        box.add_widget(Label(text="Settings", font_size=28, bold=True, size_hint_y=None, height=55))
        self.status = Label(text="Narrator: ON", font_size=22, size_hint_y=None, height=50)
        box.add_widget(self.status)
        toggle = Button(text="TURN NARRATOR ON / OFF", size_hint_y=None, height=65, background_color=(0, 0.55, 0, 1))
        toggle.bind(on_press=self.toggle)
        box.add_widget(toggle)
        test = Button(text="TEST NARRATOR VOICE", size_hint_y=None, height=60)
        test.bind(on_press=lambda b: speak("Hello Andries. I am the narrator. Created by ARK, Andries Rismart Khumalo."))
        box.add_widget(test)
        box.add_widget(Label(text="Offline: download English voice\nin phone Text-to-speech settings.", halign="center"))
        box.add_widget(back_btn(self))
        footer(box)
        self.add_widget(box)
    def toggle(self, btn):
        global NARRATOR_ON
        NARRATOR_ON = not NARRATOR_ON
        self.status.text = "Narrator: ON" if NARRATOR_ON else "Narrator: OFF"
        if NARRATOR_ON:
            speak("Narrator on")
class ARKPythonApp(App):
    title = "ARK Python Course - Created by ARK"
    def build(self):
        sm = ScreenManager()
        sm.add_widget(Home(name="home"))
        sm.add_widget(Lesson(name="lesson"))
        sm.add_widget(Compiler(name="compiler"))
        sm.add_widget(Settings(name="settings"))
        return sm
if __name__ == "__main__":
    ARKPythonApp().run()
