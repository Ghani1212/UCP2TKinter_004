import tkinter as tk
from tkinter import ttk
from tkinter import messagebox
import sqlite3

def connect_db():
    conn = sqlite3.connect('kompetisi.db')
    return conn

def create_table():
    conn = connect_db()
    cursor = conn.cursor()
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS kompetisi (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nama TEXT NOT NULL,
            asal_kampus TEXT NOT NULL,
            prodi TEXT NOT NULL,
            semester INTEGER NOT NULL
        )
    ''')
    conn.commit()
    conn.close()

# Create
def add_data():
    nama = entry_nama.get()
    asal_kampus = entry_asal_kampus.get()
    prodi = entry_prodi.get()
    semester = entry_semester.get()
    
    if not nama or not asal_kampus or not prodi or not semester:
        messagebox.showwarning("Input Error", "Semua field harus diisi!")
        return
    
    try:
        semester = int(semester)
    except ValueError:
        messagebox.showwarning("Input Error", "Semester harus berupa angka!")
        return
    
    conn = connect_db()
    cursor = conn.cursor()
    cursor.execute('''
        INSERT INTO kompetisi (nama, asal_kampus, prodi, semester)
        VALUES (?, ?, ?, ?)
    ''', (nama, asal_kampus, prodi, semester))
    conn.commit()
    conn.close()
    
    clear_entries()
    view_data()
    messagebox.showinfo("Sukses", "Data berhasil ditambahkan!")

# Read
def view_data():
    for item in tree.get_children():
        tree.delete(item)
    
    conn = connect_db()
    cursor = conn.cursor()
    cursor.execute('SELECT * FROM kompetisi')
    rows = cursor.fetchall()
    conn.close()
    
    for row in rows:
        tree.insert('', tk.END, values=row)

# Fungsi Update
def update_data():
    selected = tree.selection()
    if not selected:
        messagebox.showwarning("Selection Error", "Pilih data yang akan diupdate!")
        return
    
    item = tree.item(selected[0])
    id_ = item['values'][0]
    
    nama = entry_nama.get()
    asal_kampus = entry_asal_kampus.get()
    prodi = entry_prodi.get()
    semester = entry_semester.get()
    
    if not nama or not asal_kampus or not prodi or not semester:
        messagebox.showwarning("Input Error", "Semua field harus diisi!")
        return
    
    try:
        semester = int(semester)
    except ValueError:
        messagebox.showwarning("Input Error", "Semester harus berupa angka!")
        return
    
    conn = connect_db()
    cursor = conn.cursor()
    cursor.execute('''
        UPDATE kompetisi
        SET nama = ?, asal_kampus = ?, prodi = ?, semester = ?
        WHERE id = ?
    ''', (nama, asal_kampus, prodi, semester, id_))
    conn.commit()
    conn.close()
    
    clear_entries()
    view_data()
    messagebox.showinfo("Sukses", "Data berhasil diupdate!")

# Delete
def delete_data():
    selected = tree.selection()
    if not selected:
        messagebox.showwarning("Selection Error", "Pilih data yang akan dihapus!")
        return
    
    item = tree.item(selected[0])
    id_ = item['values'][0]
    
    conn = connect_db()
    cursor = conn.cursor()
    cursor.execute('DELETE FROM kompetisi WHERE id = ?', (id_,))
    conn.commit()
    conn.close()
    
    view_data()
    messagebox.showinfo("Sukses", "Data berhasil dihapus!")



def select_data(event):
    selected = tree.selection()
    if selected:
        item = tree.item(selected[0])
        values = item['values']
        
        clear_entries()
        entry_nama.insert(0, values[1])
        entry_asal_kampus.insert(0, values[2])
        entry_prodi.insert(0, values[3])
        entry_semester.insert(0, values[4])

#Clear
def clear_entries():
    entry_nama.delete(0, tk.END)
    entry_asal_kampus.delete(0, tk.END)
    entry_prodi.delete(0, tk.END)
    entry_semester.delete(0, tk.END)

root = tk.Tk()
root.title("Manajemen Data Kompetisi")
root.geometry("800x600")

create_table()

frame_input = tk.Frame(root)
frame_input.pack(pady=20)


tk.Label(frame_input, text="Nama:").grid(row=0, column=0, padx=10)
entry_nama = tk.Entry(frame_input, width=50)
entry_nama.grid(row=0, column=1)

tk.Label(frame_input, text="Asal Kampus:").grid(row=1, column=0, padx=10)
entry_asal_kampus = tk.Entry(frame_input, width=50)
entry_asal_kampus.grid(row=1, column=1)

tk.Label(frame_input, text="Prodi:").grid(row=2, column=0, padx=10)
entry_prodi = tk.Entry(frame_input, width=50)
entry_prodi.grid(row=2, column=1)

tk.Label(frame_input, text="Semester:").grid(row=3, column=0, padx=10)
entry_semester = tk.Entry(frame_input, width=50)
entry_semester.grid(row=3, column=1)


frame_buttons = tk.Frame(root)
frame_buttons.pack(pady=10)

btn_add = tk.Button(frame_buttons, text="Tambah", command=add_data)
btn_add.grid(row=0, column=0, padx=10)

btn_update = tk.Button(frame_buttons, text="Update", command=update_data)
btn_update.grid(row=0, column=1, padx=10)

btn_delete = tk.Button(frame_buttons, text="Hapus", command=delete_data)
btn_delete.grid(row=0, column=2, padx=10)

btn_clear = tk.Button(frame_buttons, text="Clear", command=clear_entries)
btn_clear.grid(row=0, column=3, padx=10)


columns = ("ID", "Nama", "Asal Kampus", "Prodi", "Semester")
tree = ttk.Treeview(root, columns=columns, show="headings")
tree.heading("ID", text="ID")
tree.heading("Nama", text="Nama")
tree.heading("Asal Kampus", text="Asal Kampus")
tree.heading("Prodi", text="Prodi")
tree.heading("Semester", text="Semester")
tree.pack(pady=20, fill=tk.BOTH, expand=True)


tree.bind("<<TreeviewSelect>>", select_data)


view_data()


root.mainloop()