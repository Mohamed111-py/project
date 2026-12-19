""" برنامج المساعد الذكي 
    المصمم: Larboui Mohamed 
    رمز المشروع:  0.1.1 
    التاريخ:  11/11/2026
"""

#TODO  البرنامج 

#* إستدعاء المكتبات 
from tkinter import *
from tkinter import ttk, END
from tkinter import messagebox
import pandas as pd
import sqlite3
from abc import ABCMeta, abstractmethod
import time
import winsound

#? إنشاء ملف قاعدة بيانات للبرنامج 
#file = sqlite3.connect("Smart Assistant.db")
#cursor= file.cursor()

#? واجهة البرنامج الرئيسية 
root = Tk()
root.title(" ⚡ برنامج المساعد الذكي  ⚡ ")
root.geometry("550x600+400+50")
calor = root.configure(bg="#F5F7FA")
root.resizable(0,0)

#? الصندوق Frame
my_frame = Frame(root,
                bg="#FFFFFF",
                relief="ridge",
                bd=1.5,
                height=48,
                width=550,
                )
my_frame.pack()

#? ملصق الترحيب 
welcome_label = Label(root,
                      text="مرحباً بك، محمد 👋",
                      font=("Arial",14,"bold"),
                      bg="#FCF7F7",
                      fg="#050505",
                      cursor="dot",
                     )
welcome_label.pack(anchor="e",ipadx=25, ipady=12)

#? ملصق تخصيص مظهر الشاشة 
Screen_color_Label = Label(root,
                       text=" تخصيص مظهر الشاشة ",
                       font=("arial",13,"bold"),
                       bg="#FCF7F7",
                       fg="#000000",
                       cursor="hand2"
                      )
Screen_color_Label.place(x=15, y=60)

#? ملصق الوقت والتاريخ 
date_time_l = Label(root,
                     font=("Arial",11,"bold"),
                     bg="#FCF7F7",
                     fg="#222020",
                     )
date_time_l.place(anchor="w", x=382 , y=105)
appearance = "الوضع الفاتح"
rating = 0 

def Time():
    hms = time.strftime("%Y-%m-%d | %H:%M:%S")
    date_time_l.config(text=hms)
    root.after(500, Time)
#? صندوق الأوضاع 
Screen_color = ttk.Combobox(root,
                            values=["الوضع الفاتح","الوضع الداكن","وضع راحة العيون"],
                            state="readonly",
                            cursor="hand2",
                           )
Screen_color.set(appearance)
Screen_color.place(x=17, y=87)
def notice_1():
    messagebox.showinfo("حول البرنامج ", "برنامج المساعد الذكي\n🧠 لمساعدتك على تعزيز تركيزك\nوإنجاز أعمالك بكفاءة أكبر\n 📋وتنظيم المهام اليومية \n ⏳وإدارة الوقت بفعالية")

#? زر التعريف بل البرنامج
infrmation = Button(root, 
                    text="المزيد", 
                    bd=0,
                    font=("Arial",14, "underline"), 
                    bg="#FCF7F7",
                    fg="#091077",
                    activeforeground="#091077",
                    cursor="hand2", 
                    command=notice_1
                   )
infrmation.pack(side="bottom", pady=22)

#? ملصق السؤال هل تريد معرفة المزيد عن البرنامج 
q = Label(root,
          text="معرفة المزيد عن البرنامج", 
          font=("Arial", 14, "bold"),
          bg="#FCF7F7",
          fg="#0E070D",
          cursor="question_arrow"
         )
q.pack(side="bottom")

#? الكلاسات 
class Buttone(metaclass=ABCMeta):
    """ كلاس الأزرار المجرد """
    def __init__(self, name, text, font, bg, fg, activebg, activefg, cursor, bd):
        self.name=name
        self.text=text
        self.font=font
        self.bd=bd
        self.bg=bg
        self.fg=fg
        self.activebg=activebg
        self.activefg=activefg
        self.cursor=cursor
    @abstractmethod
    def make(self):
        pass

def returning(name):
    root.deiconify()
    name.withdraw()

class Secondary_interfaces:
    """ كلاس الشاشات الثانوية للبرنامج """
    def __init__(self, name, title, bg_calor="#FCF7F7", geometry="550x600+400+50"):
        self.name=name
        self.bg_calor=bg_calor
        self.geometry=geometry
        self.title=title
    def design(self):
        self.name = Tk()
        self.name.title(self.title)
        self.name.geometry(self.geometry)
        self.name.resizable(0,0)
        self.name.config(bg=self.bg_calor)
    def Back_button(self):
        arrow = Button(self.name,
                       text="الرئيسية 🏠",
                       bd=2,
                       font=("Arial", 16, "bold"),
                       background="#1C2A3F",
                       foreground="#86DCF1",
                       activebackground="#263955",
                       activeforeground="#9AD5E4",
                       cursor="sb_left_arrow",
                       command=lambda: returning(self.name)
                      )
        arrow.pack(side="top", anchor="ne", padx=10, pady=21)

        #*  ألوان زر العودة إلى الشاشة الرئيسية 
        if appearance == "الوضع الفاتح":
            arrow.config(bg="#2D4D7E", fg="#FFFFFF", activebackground="#18345E", activeforeground="#E2EBEE")
        if appearance == "الوضع الداكن":
            arrow.config(bg="#558BCC", fg="#0F172A", activebackground="#263955", activeforeground="#9AD5E4")
        if appearance == "وضع راحة العيون":
            arrow.config(bg="#552E13", fg="#FDF9E2", activebackground="#815B3F", activeforeground="#F7EFC7")

def click(title):
    """دالة التحكم في الشاشات الثانوية """
    if appearance == "الوضع الفاتح":
        current_bg = "#ECF2F7"
    elif appearance == "الوضع الداكن":
        current_bg = "#222636"
    elif appearance == "وضع راحة العيون":
        current_bg = "#E6D8B8"
    s_r1 = Secondary_interfaces("root1",title, current_bg)
    s_r1.design()
    s_r1.Back_button()
    root.withdraw()
    if s_r1.title == " الإعدادات ":
        settings_label = Label(s_r1.name,
                               text="خصص تجربتك، بظبط وإدارة إعدادات التطبيق \n والمظهر بطريقة التي تريد ",
                               font=("Arial", 16, "bold"),
                               bg="#ECF2F7",
                               fg="#1B1B1B",
                               cursor="xterm"
                              )
        settings_label.place(anchor="nw", x=43, y=43)

        settings = Label(s_r1.name,
                        text="الإعدادات",
                        font=("Arial", 20, "bold"),
                        bg="#ECF2F7",
                        fg="#000000",
                        cursor="hand2"
                        )
        settings.place(anchor="n", x=215, y=5)

        settings_frame = Frame(master=s_r1.name, bd=3, bg="#E4E7F0", relief="ridge", height=700, width=520)
        settings_frame.pack(fill="both", expand=True, padx=15, pady=18)

        evaluation_label = Label(settings_frame,
                                 text=" تقييم البرنامج ",
                                 font=("Arial", 20, "bold"),
                                 bg="#E4E7F0",
                                 fg="#0A0A0A",
                                 cursor="heart"
                                )
        evaluation_label.pack(side="bottom", pady=90)

        #? نجوم التقييم
        
        class Stars(Buttone):
            def __init__(self, name, x, nom, text=None, font=None, bg=None, fg=None, activebg=None, activefg=None, cursor=None, bd=0):
                Buttone.__init__(self, name, text, font, bg, fg, activebg, activefg, cursor, bd)
                self.x=x
                self.nom=nom

            def make(self):
                self.name = Button(settings_frame,
                                   text="☆",
                                   font=("Segoe UI Symbol", 20, "bold"),
                                   bg="#E4E7F0",
                                   fg="#000000",
                                   activebackground="#E4E7F0",
                                   activeforeground="#000000",
                                   height=0,
                                   width=0,
                                   cursor="hand2",
                                   bd=0,
                                   name=self.nom,
                                   command=lambda: stars_shape(self.name, self.nom)
                                  )
                self.name.place(anchor="n", x=self.x, y=380)

            def stars_calor(self, bg, fg, abg, afg):
                self.name.config(bg=bg, fg=fg, activebackground=abg, activeforeground=afg)

        star1 = Stars("star1", 197, "b1")
        star1.make()
        star2 = Stars("star2", 232, "b2")
        star2.make()
        star3 = Stars("star3", 262, "b3")
        star3.make()
        star4 = Stars("star4", 292, "b4")
        star4.make()
        star5 = Stars("star5", 322, "b5")
        star5.make()

        def stars_shape(name, nom):
            global rating
            star = "★" if name.cget("text") == "☆" else "☆"
            name.config(text=star)
            if nom == "b5":
                star1.name.config(text="★")
                star2.name.config(text="★")
                star3.name.config(text="★")
                star4.name.config(text="★")
                rating = 5 if star == "★" else 4
            if nom =="b4":
                star1.name.config(text="★")
                star2.name.config(text="★")
                star3.name.config(text="★")
                star5.name.config(text="☆")
                rating = 4 if star == "★" else 3
            if nom == "b3":
                star1.name.config(text="★")
                star2.name.config(text="★")
                star4.name.config(text="☆")
                star5.name.config(text="☆")
                rating = 3 if star == "★" else 2
            if nom == "b2":
                star1.name.config(text="★")
                star3.name.config(text="☆")
                star4.name.config(text="☆")
                star5.name.config(text="☆")
                rating = 2 if star == "★" else 1
            if nom == "b1":
                star2.name.config(text="☆")
                star3.name.config(text="☆")
                star4.name.config(text="☆")
                star5.name.config(text="☆")
                rating = 1 if star == "★" else 0
            
        def program_evaluation():
            global rating
            if rating == 0:
                messagebox.showwarning("تنبيه", "عليك أولا إدراج تقييمك")
            else:
                messagebox.showinfo("شكرا لك", f"تم حفظ تقييمك بنجاح \n {rating}{'★'}")

        valuable = Button(settings_frame,
                          text="حفظ التقييم",
                          bd=0,
                          font=("Arial", 15, "underline"),
                          bg="#E4E7F0",
                          fg="#3CE31C",
                          activebackground="#E4E7F0",
                          activeforeground="#3CE31C",
                          cursor="hand2",
                          command=program_evaluation,
                         )
        valuable.place(anchor="sw", x=220, y=473)

        person_label = Label(settings_frame, 
                            text="👤 الملف الشخصي",
                            font=("Arial", 16, "bold"),
                            bg="#E4E7F0",
                            fg="#2D4D7E",
                            cursor="arrow"
                            )
        person_label.pack(anchor="ne", padx=15, pady=5)

        name_label = Label(settings_frame, 
                            text=":الإسم",
                            font=("Arial", 14, "bold"),
                            bg="#E4E7F0",
                            fg="#1E293B",
                            cursor="arrow"
                            )
        name_label.pack(anchor="ne", padx=15, pady=15)

        name_entry = Entry(settings_frame, 
                            font=("Arial", 14, "bold"),
                            bg="#D4D7E2",
                            fg="#131212",
                            cursor="xterm",
                            bd=1.5,
                            width=16,
                            justify="right"
                            )
        name_entry.place(anchor="n", x=343, y=59)

        age_label = Label(settings_frame, 
                            text=":العمر",
                            font=("Arial", 14, "bold"),
                            bg="#E4E7F0",
                            fg="#1E293B",
                            cursor="arrow"
                            )
        age_label.place(anchor="n", x=180, y=59)

        age_entry = Entry(settings_frame, 
                            font=("Arial", 14, "bold"),
                            bg="#D4D7E2",
                            fg="#131212",
                            cursor="xterm",
                            bd=1.5,
                            width=11,
                            justify="center"
                            )
        age_entry.place(anchor="n", x=77, y=59)

        #? ظبط ألوان شاشة الإعدادات 
        if appearance == "الوضع الداكن":
            settings_label.config(bg="#222636", fg="#EEE4E4")
            settings.config(bg="#222636", fg="#FFFFFF")
            settings_frame.config(bg="#333558")
            evaluation_label.config(bg="#333558", fg="#DADEE2")
            valuable.config(bg="#333558", fg="#0F0F0F", activebackground="#333558", activeforeground="#0F0F0F")
            bg="#333558"
            fg="#E8EAF1"
            star1.stars_calor(bg, fg, bg, fg)
            star2.stars_calor(bg, fg, bg, fg)
            star3.stars_calor(bg, fg, bg, fg)
            star4.stars_calor(bg, fg, bg, fg)
            star5.stars_calor(bg, fg, bg, fg)
            person_label.config(bg="#333558", fg="#94C7F5")
        elif appearance == "وضع راحة العيون":
            settings_label.config(bg="#E6D8B8", fg="#161515")
            settings.config(bg="#E6D9BC", fg="#111010")
            settings_frame.config(bg="#E7E2BE")
            evaluation_label.config(bg="#E7E2BE", fg="#181717")
            valuable.config(bg="#E7E2BE", fg="#5177F5", activebackground="#E7E2BE", activeforeground="#5177F5")
            bg="#E7E2BE"
            fg="#161515"
            star1.stars_calor(bg, fg, bg, fg)
            star2.stars_calor(bg, fg, bg, fg)
            star3.stars_calor(bg, fg, bg, fg)
            star4.stars_calor(bg, fg, bg, fg)
            star5.stars_calor(bg, fg, bg, fg)
            person_label.config(bg="#E7E2BE", fg="#8F5832")

    elif s_r1.title == "التنبيهات":
        pass
    elif s_r1.title == " التركيز ":
        pass  
    elif s_r1.title == " المكتبة ":
        pass
    elif s_r1.title == "الأهداف":
        pass

class Secondary_buttons(Buttone):
    """ كلاس الأزرار الرئيسية الموروث """
    def __init__(self, name, text, font, bg, fg, activebg, activefg, cursor, bd):
        Buttone.__init__(self, name, text, font, bg, fg, activebg, activefg, cursor, bd)
    def make(self):
        self.name = Button(my_frame,
                           text=self.text,
                           font=self.font,
                           bg=self.bg,
                           fg=self.fg, 
                           activebackground=self.activebg,
                           activeforeground=self.activefg,
                           cursor=self.cursor,
                           bd=self.bd,
                           padx=15,
                           command=lambda: click(self.text)
                           ) 
        self.name.pack(side="left", padx=1)

class Monitor_buttons(Buttone):
    """ كلاس أزرار الشاشات الموروثة """
    def __init__(self, name, master, text, font, bd, bg, fg, activebg, activefg, cursor, side=None, ipadx=None, ipady=None):
        super().__init__(name, text, font, bg, fg, activebg, activefg, cursor, bd)
        self.master=master
        self.ipadx=ipadx
        self.ipady=ipady
        self.side=side
    def make(self):
        self.name = Button(self.master,
                           text=self.text,
                           font=self.font,
                           bd=self.bd,
                           background=self.bg,
                           foreground=self.fg,
                           activebackground=self.activebg,
                           activeforeground=self.activefg,
                           cursor=self.cursor,
                          )
        self.name.pack(side=self.side, ipadx=self.ipadx, ipady=self.ipady)

#? كائنات الأزرار العلوية 
b1=Secondary_buttons("b1", "الأهداف", ("Arial",17,"bold"), "#B1B0B0","#000000", "#FFFFFF","#000000","hand2", 1.5)
b1.make()
b2=Secondary_buttons("b1", " التركيز ", ("Arial",17,"bold"), "#B1B0B0","#000000", "#FFFFFF","#000000","hand2", 1.5)
b2.make()
b3=Secondary_buttons("b1", "المكتبة", ("Arial",17,"bold"), "#B1B0B0","#000000", "#FFFFFF","#000000","hand2", 1.5)
b3.make()
b4=Secondary_buttons("b1", "التنبيهات", ("Arial",17,"bold"), "#B1B0B0","#000000", "#FFFFFF","#000000","hand2", 1.5)
b4.make()
b5=Secondary_buttons("b1", " الإعدادات ", ("Arial",17,"bold"), "#B1B0B0","#000000", "#FFFFFF","#000000","hand2", 1.5)
b5.make()

def abbreviation(calor, c2):
    """ دالة ألوان الأزرار العلوية"""
    b1.name.config(bg=calor, fg=c2)
    b2.name.config(bg=calor, fg=c2)
    b3.name.config(bg=calor, fg=c2)
    b4.name.config(bg=calor, fg=c2)
    b5.name.config(bg=calor, fg=c2)

def display(event):
    """ دالة التحكم في ألوان الوسائط حسب الوضع """
    global appearance
    appearance= Screen_color.get()

    if appearance == "الوضع الفاتح":
        root.configure(bg="#ECF2F7")
        Screen_color_Label.config(bg="#ECF2F7")
        Screen_color_Label.config(fg="#131212")
        welcome_label.config(bg="#ECF2F7", fg="#000000")
        date_time_l.config(bg="#ECF2F7", fg="#222020")
        abbreviation("#2D4D7E", "#FFFFFF")
        q.config(bg="#ECF2F7")
        q.config(fg="#1A1515")
        my_frame.config(bg="#EFF3F7")
        infrmation.config(bg="#ECF2F7")
        infrmation.config(fg="#091077")
        infrmation.config(activebackground="#ECF2F7")
        infrmation.config(activeforeground="#091077")
    elif appearance == "الوضع الداكن":
        root.configure(bg="#222636")
        Screen_color_Label.config(bg="#222636")
        Screen_color_Label.config(fg="#F0E7E7")
        welcome_label.config(bg="#222636", fg="#FFFFFF")
        date_time_l.config(bg="#222636", fg="#FFFFFF")
        my_frame.config(bg="#2C3357")
        abbreviation("#384F7A", "#FCFCFC")
        q.config(bg="#222636")
        q.config(fg="#D6D7E0")
        infrmation.config(bg="#222636")
        infrmation.config(fg="#889AE2")
        infrmation.config(activebackground="#222636")
        infrmation.config(activeforeground="#889AE2")
    elif appearance == "وضع راحة العيون":
        root.configure(bg="#E6D8B8")
        Screen_color_Label.config(bg="#E6D8B8")
        Screen_color_Label.config(fg="#0E0D0D")
        welcome_label.config(bg="#E6D8B8", fg="#000000")
        date_time_l.config(bg="#E6D8B8", fg="#222020")
        my_frame.config(bg="#F8F3D6")
        abbreviation("#E4DCC0", "#080808")
        q.config(bg="#E6D8B8")
        q.config(fg="#000000")
        infrmation.config(bg="#E6D8B8")
        infrmation.config(fg="#11205E")
        infrmation.config(activebackground="#E6D8B8")
        infrmation.config(activeforeground="#11205E")
Screen_color.bind("<<ComboboxSelected>>", display)
Time()


display(None)
root.mainloop()
#! إغلاق ملف قاعدة البيانات 
#file.close()
print("")
