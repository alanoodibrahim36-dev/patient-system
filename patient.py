#الوراثه الفرديه والمتتاليه والمجموعات وبيانات المريض والقوائم والاضافه والحذف واكبر واصغر قيمه
class Person:
  def __init__(self, patient_id, name, age, disease):
    self.patient_id = patient_id
    self.name = name
    self.age = age
    self.disease = disease


class GaitPatient(Person):
  def __init__(self, patient_id, name, age, disease):
    super().__init__(patient_id, name, age, disease)
    self.gait_readings = []
    self.detected_conditions = set()

  def add_reading(self, value):
    self.gait_readings.append(value)

  def remove_reading(self, value):
    if value in self.gait_readings:
      self.gait_readings.remove(value)
      return True
    return False

  def add_condition(self, condition):
    self.detected_conditions.add(condition)

  def remove_condition(self, condition):
    self.detected_conditions.discard(condition)


class GaitRecordAnalyzer(GaitPatient):
  def get_min_reading(self):
    if not self.gait_readings:
      return None
    return min(self.gait_readings)

  def get_max_reading(self):
    if not self.gait_readings:
      return None
    return max(self.gait_readings)

  def evaluate_range(self, min_normal, max_normal):
    low = self.get_min_reading()
    high = self.get_max_reading()
    if low is None or high is None:
      return "Insufficient readings"
    if low < min_normal or high > max_normal:
      return "Out of normal range"
    return "Normal range"