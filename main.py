from pyscript import display, document

def add_classmate(e):
    document.getElementById('output').innerHTML = " "

class Classmate: #Adding yourself,
    def init(self, name, section, favs):
        self.name = name
        self.section = section
        self.favs = favs #Ma'am I don't know why can't I add yourself but I'll fix it when its skillstest

#Classmate1
    Classmate1 = ("Lian", "Emerald", "English" ) #To show what is their name and section

    def introduction(self):
        return f"Hi! I am {self.name} from {self.section} and my favourite subject is {self.favs}" #I put the self.blank so it can show up in the this statement

#Classmate2
class Classmate:
    def init(self, name, section, favs):
        self.name = name
        self.section = section
        self.favs = favs

    Classmate2 = ("Cyrene", "Emerald", "Science" )

    def introduction(self):
        return f"Hi there! I am {self.name} from {self.section} and my favourite subject is {self.favs}"

#Classmate3
class Classmate:
    def init(self, name, section, favs):
        self.name = name
        self.section = section
        self.favs = favs

    Classmate3 = ("Emille", "Emerald", "Math" )

    def introduction(self):
        return f"Hi there I am {self.name} from {self.section} and my favourite subject is {self.favs}"

#Classmate4
class Classmate:
    def init(self, name, section, favs):
        self.name = name
        self.section = section
        self.favs = favs

    Classmate4 = ("Rycob", "Emerald", "PE" )

    def introduction(self):
        return f"Hi there! I am {self.name} from {self.section} and my favourite subject is {self.favs}"

#Classmate5
class Classmate:
    def init(self, name, section, favs):
        self.name = name
        self.section = section
        self.favs = favs

    Classmate5 = ("Migi", "Emerald", "ICT" )

    def introduction(self):
        return f"Hi there! I am {self.name} from {self.section} and my favourite subject is {self.favs}"

def show_list(e):
    document.getElementById('output').innerHTML = " "

    classmate_introductions = ["Hi there! I am Lian from Emerald and my favourite subject is English", 
                               "Hi there! I am Cyrene from Emerald and my favourite subject is Science",
                               "Hi there! I am Emille from Emerald and my favourite subject is Math",
                               "Hi there! I am Rycob from Emerald and my favourite subject is PE",
                               "Hi there! I am Migi from Emerald and my favourite subject is ICT"] #to show the list 

    for classmate_intros in classmate_introductions:
        display(classmate_intros, target="output")