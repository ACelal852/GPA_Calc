import tkinter as tk
from tkinter import messagebox

def clear_screen():
    for widget in root.winfo_children():
        widget.destroy()

def main_screen():
    clear_screen()
    tk.Label(root, text="Bir seçenek seçin:").pack(pady=10)
    tk.Button(root, text="Bu Dönem Yapman Gereken Ortalama", width=30, command=GPA_needed).pack(pady=5)
    tk.Button(root, text="Dönem Ortalamasını Hesapla", width=30, command=GPA_calc).pack(pady=5)

def calculate_needed_gpa():
    print(entries)
    try:
        target = float(entries[0].get())
        current = float(entries[1].get())
        credits_taken = float(entries[2].get())
        credits_this_term = float(entries[3].get())
        needed_gpa = (target * (credits_taken + credits_this_term) - current * credits_taken) / credits_this_term
        if needed_gpa > 4.0:
            messagebox.showinfo("Sonuç", "Hedef ortalamaya ulaşmak mümkün değil.")
        else:
            messagebox.showinfo("Sonuç", f"Bu dönem yapman gereken ortalama: {needed_gpa:.2f}")
    except:
        messagebox.showerror("Hata", "Geçerli sayılar girin")

def hesapla():
    try:
        notlar = [float(e.get()) for e in entries if e.get()]
        ort = sum(notlar) / len(notlar)
        messagebox.showinfo("Sonuç", f"Ortalama: {ort:.2f}")
    except:
        messagebox.showerror("Hata", "Geçerli sayılar girin")

def GPA_needed():
    clear_screen()
    global entries
    entries = []
    tk.Label(root, text="Bu Dönem Yapman Gereken Ortalama").grid(row=0, columnspan=2)
    tk.Label(root, text="Hedef Ortalama:").grid(row=1, column=0)
    e0 = tk.Entry(root)
    e0.grid(row=1, column=1)
    entries.append(e0)
    tk.Label(root, text="Mevcut Ortalama:").grid(row=2, column=0)
    e1 = tk.Entry(root)
    e1.grid(row=2, column=1)
    entries.append(e1)
    tk.Label(root, text="Şuana Kadar Alınan Kredi Sayısı:").grid(row=3, column=0)
    e2 = tk.Entry(root)
    e2.grid(row=3, column=1)
    entries.append(e2)
    tk.Label(root, text="Bu Dönem Alınacak Kredi Sayısı:").grid(row=4, column=0)
    e3 = tk.Entry(root)
    e3.grid(row=4, column=1)
    entries.append(e3)
    tk.Button(root, text="Hesapla", command=calculate_needed_gpa).grid(row=6, columnspan=2)
    tk.Button(root, text="Geri Dön", command=main_screen).grid(row=7, columnspan=2, pady=10)

def validate_course_count(P):
        if P == "":
            return True
        try:
            val = int(P)
            return 1 <= val <= 10
        except ValueError:
            return False

def create_grade_entries(format_type, course_count):
    clear_screen()
    global grades
    grades = []
    global credits
    credits = []
    try:
        count = int(course_count)
        if count < 1 or count > 10:
            raise ValueError
    except ValueError:
        messagebox.showerror("Hata", "Lütfen 1 ile 10 arasında geçerli bir sayı girin.")
        main_screen()
        return

    grade_mappings = {
        1: {"A": 4.0, "A-": 3.7, "B+": 3.3, "B": 3.0, "B-": 2.7, "C+": 2.3, "C": 2.0, "C-": 1.7, "D+": 1.3, "D": 1.0, "F": 0.0},
        2: {"AA": 4.0, "AB": 3.5, "BA": 3.5, "BB": 3.0, "BC": 2.5, "CB": 2.5, "CC": 2.0, "CD": 1.5, "DC": 1.5, "DD": 1.0, "FF": 0.0},
        3: {"AA": 4.0, "BA": 3.5, "BB": 3.0, "CB": 2.5, "CC": 2.0, "DC": 1.5, "DD": 1.0, "FF": 0.0},
        4: {"A1": 4.0, "A2": 3.75, "A3": 3.5, "B1": 3.25, "B2": 3.0, "B3": 2.75, "C1": 2.5, "C2": 2.25, "C3": 2.0, "D": 1.75, "F": 0.0}
    }

    selected_mapping = grade_mappings.get(format_type)

    for i in range(count):
        tk.Label(root, text=f"Ders {i+1} Notu:").grid(row=i+1, column=0)
        
        grade_var = tk.StringVar(value=list(selected_mapping.keys())[0])
        option = tk.OptionMenu(root, grade_var, *selected_mapping.keys())
        option.grid(row=i+1, column=1)
        grades.append(grade_var)
        
        tk.Label(root, text="kredisi: ").grid(row=i+1, column=2)
        
        credit_var = tk.StringVar()
        tk.Entry(root, textvariable=credit_var).grid(row=i+1, column=3)
        credits.append(credit_var)

    def calculate_gpa():
        try:
            total_credits = 0            
            total_points = 0
            for e in grades:
                grade = e.get().strip()
                credit = float(credits[grades.index(e)].get())
                if credit <= 0:
                    raise ValueError("Kredi 0 veya negatif olamaz.")
                if grade in selected_mapping:
                    total_points += selected_mapping[grade]*credit
                else:
                    raise ValueError(f"Geçersiz not: {grade}")
                if credit:
                    total_credits += credit
            if total_credits == 0:
                raise ValueError("Toplam kredi 0 olamaz.")
            gpa = total_points / total_credits
            messagebox.showinfo("Sonuç", f"Dönem Ortalaması: {gpa:.2f}")
        except ValueError as ve:
            messagebox.showerror("Hata", str(ve))
    tk.Button(root, text="Hesapla", command=calculate_gpa).grid(row=count+1, columnspan=2)
    tk.Button(root, text="Geri Dön", command=main_screen).grid(row=count+2, columnspan=2, pady=10)

def GPA_calc():
    clear_screen()
    global entries
    entries = []
    tk.Label(root, text="Harf Notu Formatını seçiniz").grid(row=0, columnspan=2)
    grade_format = tk.IntVar(value=1)  # Varsayılan olarak ilk seçenek seçili

    tk.Radiobutton(root, text="A, A-, B+, B, B-, C+...", variable=grade_format, value=1).grid(row=1, column=0, sticky="w")
    tk.Radiobutton(root, text="AA, AB, BA, BB, BC, CB...", variable=grade_format, value=2).grid(row=2, column=0, sticky="w")
    tk.Radiobutton(root, text="AA, BA, BB, CB, CC...", variable=grade_format, value=3).grid(row=3, column=0, sticky="w")
    tk.Radiobutton(root, text="A1, A2, A3, B1, B2, B3...", variable=grade_format, value=4).grid(row=4, column=0, sticky="w")
    tk.Label(root, text="Alacağınız Ders Sayısını giriniz").grid(row=5, columnspan=2)
    
    vcmd = (root.register(validate_course_count), '%P')
    count_courses = tk.Entry(root,validate="key", validatecommand=vcmd)
    count_courses.grid(row=5, column=3, columnspan=1, sticky="w")

    vcmd = (root.register(validate_course_count), '%P')
    tk.Button(root, text="Onayla", command=lambda: create_grade_entries(grade_format.get(), count_courses.get())).grid(row=7, columnspan=2, pady=5)

""" 
    for i in range(5):
        tk.Label(root, text=f"Not {i+1}:").grid(row=i+1, column=0)
        e = tk.Entry(root)
        e.grid(row=i+1, column=1)
        entries.append(e)
    tk.Button(root, text="Hesapla", command=hesapla).grid(row=6, columnspan=2)
    tk.Button(root, text="Geri Dön", command=main_screen).grid(row=7, columnspan=2, pady=10)
            """ 
            
root = tk.Tk()
root.title("GPA Hesaplama")
window_width = 400
window_height = 350

# Ekran boyutunu al
screen_width = root.winfo_screenwidth()
screen_height = root.winfo_screenheight()

# Ortalamak için koordinatları hesapla
x = (screen_width // 2) - (window_width // 2)
y = (screen_height // 2) - (window_height // 2)

root.geometry(f"{window_width}x{window_height}+{x}+{y}")  # Ortada açılır


main_screen()

root.mainloop()