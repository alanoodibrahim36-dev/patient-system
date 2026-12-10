#الوراثه الهرميه والحالات العصبيه وفحص المؤشرات
class NeurologicalCondition:
  def __init__(self, name, min_normal, max_normal):
    self.name = name
    self.min_normal = min_normal
    self.max_normal = max_normal

  def check_indicator(self, analyzer):
    return analyzer.evaluate_range(self.min_normal, self.max_normal)


class ParkinsonCondition(NeurologicalCondition):
  def __init__(self):
    super().__init__("باركنسون", 1.0, 1.4)


class AtaxiaCondition(NeurologicalCondition):
  def __init__(self):
    super().__init__("الرنح", 0.9, 1.35)


class NeuropathyCondition(NeurologicalCondition):
  def __init__(self):
    super().__init__("اعتلال الأعصاب", 1.05, 1.45)