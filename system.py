#ادراه قاموس المرضى تحديد اسم المرض العربي تلقيائيا وحساب الاحصاءات وتحليل المريض الوراثه المتعدده
from conditions import AtaxiaCondition, NeuropathyCondition, ParkinsonCondition


class DataStoreMixin:
  def __init__(self):
    self.patients = {}

  def add_patient(self, patient):
    self.patients[patient.patient_id] = patient

  def delete_patient(self, patient_id):
    if patient_id in self.patients:
      del self.patients[patient_id]
      return True
    return False


class StatsMixin:
  def summarize_readings(self, readings):
    if not readings:
      return {"min": None, "max": None}
    return {"min": min(readings), "max": max(readings)}


class GaitSystem(DataStoreMixin, StatsMixin):
  def __init__(self):
    DataStoreMixin.__init__(self)
    self.conditions = [
        ParkinsonCondition(),
        AtaxiaCondition(),
        NeuropathyCondition(),
    ]
    self.disease_map = {
        "P01": "باركنسون",
        "P02": "الرنح",
        "P03": "اعتلال الأعصاب",
    }

  def assign_disease(self, patient_id, age):
    if patient_id in self.disease_map:
      return self.disease_map[patient_id]
    if age >= 60:
      return "باركنسون"
    if age >= 40:
      return "اعتلال الأعصاب"
    return "الرنح"

  def get_patient(self, patient_id):
    return self.patients.get(patient_id)

  def analyze_patient(self, patient_id):
    patient = self.get_patient(patient_id)
    if not patient:
      return None

    patient.detected_conditions.clear()
    for cond in self.conditions:
      status = cond.check_indicator(patient)
      if status != "Normal range":
        patient.add_condition(cond.name)

    return {
        "id": patient.patient_id,
        "name": patient.name,
        "age": patient.age,
        "disease": patient.disease,
        "min": patient.get_min_reading(),
        "max": patient.get_max_reading(),
        "detected_conditions": patient.detected_conditions,
        "readings": patient.gait_readings,
    }