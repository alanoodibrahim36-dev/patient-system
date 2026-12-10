import tkinter as tk
from tkinter import messagebox, ttk

from patient import GaitRecordAnalyzer
from system import GaitSystem


class GaitGUIApp:

  def __init__(self, root):
    self.root = root
    self.root.title("Gait Analysis System for Neurological Diseases")
    self.root.geometry("920x620")
    self.root.minsize(820, 560)

    self.system = GaitSystem()
    self._build_ui()

  def _build_ui(self):
    style = ttk.Style()
    style.theme_use("clam")

    header = tk.Frame(self.root, bg="#1e3a5f", padx=16, pady=12)
    header.pack(fill="x")

    tk.Label(
        header,
        text="Gait Analysis System for Neurological Diseases",
        font=("Segoe UI", 15, "bold"),
        fg="white",
        bg="#1e3a5f",
    ).pack(anchor="w")

    main_container = tk.Frame(self.root, padx=14, pady=14)
    main_container.pack(fill="both", expand=True)

    left_col = tk.Frame(main_container)
    left_col.pack(side="left", fill="both", expand=True, padx=(0, 8))

    right_col = tk.Frame(main_container)
    right_col.pack(side="right", fill="both", expand=True, padx=(8, 0))

    # --- 1. Add / Delete Patient ---
    patient_box = ttk.LabelFrame(
        left_col, text="1. Patient Management", padding=10
    )
    patient_box.pack(fill="x", pady=(0, 10))

    ttk.Label(patient_box, text="Patient ID:").grid(
        row=0, column=0, sticky="w", pady=4
    )
    self.id_entry = ttk.Entry(patient_box, width=22)
    self.id_entry.grid(row=0, column=1, sticky="ew", padx=6, pady=4)

    ttk.Label(patient_box, text="Patient Name:").grid(
        row=1, column=0, sticky="w", pady=4
    )
    self.name_entry = ttk.Entry(patient_box, width=22)
    self.name_entry.grid(row=1, column=1, sticky="ew", padx=6, pady=4)

    ttk.Label(patient_box, text="Patient Age:").grid(
        row=2, column=0, sticky="w", pady=4
    )
    self.age_entry = ttk.Entry(patient_box, width=22)
    self.age_entry.grid(row=2, column=1, sticky="ew", padx=6, pady=4)

    ttk.Label(patient_box, text="Assigned Disease:").grid(
        row=3, column=0, sticky="w", pady=4
    )
    self.disease_var = tk.StringVar(value="-")
    self.disease_lbl = tk.Label(
        patient_box,
        textvariable=self.disease_var,
        font=("Segoe UI", 10, "bold"),
        fg="#0f5132",
    )
    self.disease_lbl.grid(row=3, column=1, sticky="w", padx=6, pady=4)

    patient_box.columnconfigure(1, weight=1)

    p_btn_frame = tk.Frame(patient_box)
    p_btn_frame.grid(row=4, column=0, columnspan=2, sticky="ew", pady=(8, 0))

    ttk.Button(
        p_btn_frame, text="Add Patient", command=self.add_patient
    ).pack(side="left", expand=True, fill="x", padx=(0, 4))
    ttk.Button(
        p_btn_frame, text="Delete Patient", command=self.delete_patient
    ).pack(side="left", expand=True, fill="x", padx=(4, 0))

    # --- 2. Gait Readings ---
    reading_box = ttk.LabelFrame(
        left_col, text="2. Gait Readings (List)", padding=10
    )
    reading_box.pack(fill="x", pady=(0, 10))

    ttk.Label(reading_box, text="Target Patient ID:").grid(
        row=0, column=0, sticky="w", pady=4
    )
    self.r_pid_entry = ttk.Entry(reading_box, width=22)
    self.r_pid_entry.grid(row=0, column=1, sticky="ew", padx=6, pady=4)

    ttk.Label(reading_box, text="Reading Value:").grid(
        row=1, column=0, sticky="w", pady=4
    )
    self.reading_entry = ttk.Entry(reading_box, width=22)
    self.reading_entry.grid(row=1, column=1, sticky="ew", padx=6, pady=4)

    reading_box.columnconfigure(1, weight=1)

    r_btn_frame = tk.Frame(reading_box)
    r_btn_frame.grid(row=2, column=0, columnspan=2, sticky="ew", pady=(8, 0))

    ttk.Button(
        r_btn_frame, text="Add Reading", command=self.add_reading
    ).pack(side="left", expand=True, fill="x", padx=(0, 4))
    ttk.Button(
        r_btn_frame, text="Delete Reading", command=self.delete_reading
    ).pack(side="left", expand=True, fill="x", padx=(4, 0))

    # --- 3. Analysis Trigger ---
    analysis_box = ttk.LabelFrame(
        left_col, text="3. Analysis & Report", padding=10
    )
    analysis_box.pack(fill="x")

    ttk.Label(analysis_box, text="Patient ID:").grid(
        row=0, column=0, sticky="w", pady=4
    )
    self.a_pid_entry = ttk.Entry(analysis_box, width=22)
    self.a_pid_entry.grid(row=0, column=1, sticky="ew", padx=6, pady=4)
    analysis_box.columnconfigure(1, weight=1)

    ttk.Button(
        analysis_box,
        text="Analyze & Show Report",
        command=self.analyze_patient,
    ).grid(row=1, column=0, columnspan=2, sticky="ew", pady=(8, 0))

    # --- Right Column: Registered Patients Table & Report Output ---
    table_box = ttk.LabelFrame(
        right_col, text="Registered Patients", padding=10
    )
    table_box.pack(fill="both", expand=True, pady=(0, 10))

    columns = ("id", "name", "age", "disease", "readings_count")
    self.tree = ttk.Treeview(
        table_box, columns=columns, show="headings", height=8
    )
    self.tree.heading("id", text="ID")
    self.tree.heading("name", text="Name")
    self.tree.heading("age", text="Age")
    self.tree.heading("disease", text="Disease")
    self.tree.heading("readings_count", text="Readings")

    self.tree.column("id", width=70, anchor="center")
    self.tree.column("name", width=120, anchor="w")
    self.tree.column("age", width=60, anchor="center")
    self.tree.column("disease", width=120, anchor="center")
    self.tree.column("readings_count", width=80, anchor="center")

    self.tree.pack(side="left", fill="both", expand=True)
    self.tree.bind("<<TreeviewSelect>>", self.on_row_select)

    scrollbar = ttk.Scrollbar(
        table_box, orient="vertical", command=self.tree.yview
    )
    self.tree.configure(yscrollcommand=scrollbar.set)
    scrollbar.pack(side="right", fill="y")

    report_box = ttk.LabelFrame(
        right_col, text="Gait Analysis Report", padding=10
    )
    report_box.pack(fill="both", expand=True)

    self.report_text = tk.Text(
        report_box, height=11, font=("Consolas", 10), wrap="word"
    )
    self.report_text.pack(fill="both", expand=True)

  def _sync_id_fields(self, pid):
    for entry in (self.id_entry, self.r_pid_entry, self.a_pid_entry):
      entry.delete(0, tk.END)
      entry.insert(0, pid)

  def refresh_table(self):
    for row in self.tree.get_children():
      self.tree.delete(row)
    for pid, p in self.system.patients.items():
      self.tree.insert(
          "",
          tk.END,
          values=(pid, p.name, p.age, p.disease, len(p.gait_readings)),
      )

  def on_row_select(self, _event):
    selected = self.tree.selection()
    if not selected:
      return
    values = self.tree.item(selected[0], "values")
    if values:
      pid, name, age, disease, _ = values
      self._sync_id_fields(pid)
      self.name_entry.delete(0, tk.END)
      self.name_entry.insert(0, name)
      self.age_entry.delete(0, tk.END)
      self.age_entry.insert(0, age)
      self.disease_var.set(disease)

  def add_patient(self):
    pid = self.id_entry.get().strip()
    name = self.name_entry.get().strip()
    age_raw = self.age_entry.get().strip()

    if not pid or not name or not age_raw:
      messagebox.showwarning(
          "Missing Data", "Please enter Patient ID, Name, and Age."
      )
      return

    try:
      age = int(age_raw)
    except ValueError:
      messagebox.showerror("Invalid Age", "Age must be a valid integer.")
      return

    disease = self.system.assign_disease(pid, age)
    self.disease_var.set(disease)

    patient = GaitRecordAnalyzer(pid, name, age, disease)
    self.system.add_patient(patient)
    self._sync_id_fields(pid)
    self.refresh_table()

    messagebox.showinfo(
        "Success", f"Patient added successfully.\nAssigned Disease: {disease}"
    )

  def delete_patient(self):
    pid = self.id_entry.get().strip()
    if not pid:
      messagebox.showwarning(
          "Missing ID", "Please enter a Patient ID to delete."
      )
      return

    if self.system.delete_patient(pid):
      self.disease_var.set("-")
      self.refresh_table()
      self.report_text.delete("1.0", tk.END)
      messagebox.showinfo("Deleted", f"Patient '{pid}' deleted successfully.")
    else:
      messagebox.showerror("Not Found", f"Patient '{pid}' not found.")

  def add_reading(self):
    pid = self.r_pid_entry.get().strip()
    val_raw = self.reading_entry.get().strip()

    patient = self.system.get_patient(pid)
    if not patient:
      messagebox.showerror("Not Found", f"Patient '{pid}' not found.")
      return

    try:
      value = float(val_raw)
    except ValueError:
      messagebox.showerror("Invalid Value", "Gait reading must be numeric.")
      return

    patient.add_reading(value)
    self.reading_entry.delete(0, tk.END)
    self.refresh_table()
    messagebox.showinfo("Added", f"Reading {value} added for '{pid}'.")

  def delete_reading(self):
    pid = self.r_pid_entry.get().strip()
    val_raw = self.reading_entry.get().strip()

    patient = self.system.get_patient(pid)
    if not patient:
      messagebox.showerror("Not Found", f"Patient '{pid}' not found.")
      return

    try:
      value = float(val_raw)
    except ValueError:
      messagebox.showerror("Invalid Value", "Gait reading must be numeric.")
      return

    if patient.remove_reading(value):
      self.reading_entry.delete(0, tk.END)
      self.refresh_table()
      messagebox.showinfo("Deleted", f"Reading {value} removed from '{pid}'.")
    else:
      messagebox.showwarning(
          "Not Found", f"Reading {value} not found for '{pid}'."
      )

  def analyze_patient(self):
    pid = self.a_pid_entry.get().strip()
    report = self.system.analyze_patient(pid)
    if not report:
      messagebox.showerror("Not Found", f"Patient '{pid}' not found.")
      return

    detected = (
        ", ".join(sorted(report["detected_conditions"]))
        if report["detected_conditions"]
        else "No significant deviation"
    )

    lines = [
        "=== Gait Analysis Report ===",
        f"ID: {report['id']}",
        f"Name: {report['name']}",
        f"Age: {report['age']}",
        f"Assigned Disease: {report['disease']}",
        f"Readings (List): {report['readings']}",
        f"Min Value: {report['min']}",
        f"Max Value: {report['max']}",
        f"Detected Conditions (Set): {detected}",
    ]

    self.report_text.delete("1.0", tk.END)
    self.report_text.insert(tk.END, "\n".join(lines))


def main():
  root = tk.Tk()
  app = GaitGUIApp(root)
  root.mainloop()


if __name__ == "__main__":
  main()