#take all functions from Bmi calculator
#convert to class
#define list of person, and print their BMI


 
class patient:
    def __init__(self, name, weight, height):
        self.name = name
        self.weight = weight
        self.height = height
        
class BmiCalculator:
    def bmi_calc(self, weight, height):
     if height <= 0:
            return 0.0
     return round(weight / (height ** 2), 2)

    def get_bmi_category(self, bmi_value):
       
        if bmi_value < 18.5:
            return 'Underweight'
        elif 18.5 <= bmi_value < 25:
            return 'Normal'
        elif 25 <= bmi_value < 30:
            return 'Overweight'
        else:
            return 'Obese'
      
person = [ 
    patient("Ram", 65,1.85),
    patient("Swaroop", 80,1.75),
    patient("Teja", 95, 1.65)
]
calculator = BmiCalculator()

for patient in person:
    bmi = calculator.bmi_calc(patient.weight, patient.height)
    category = calculator.get_bmi_category(bmi)
    print(patient.name,bmi,category)
    