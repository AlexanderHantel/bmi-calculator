import numbers

class BmiCalculator:
    
    @staticmethod
    def calculate_bmi(weight, height):
        if not isinstance(weight, numbers.Number):
            raise TypeError("Weight should be a number")
        
        if not isinstance(height, numbers.Number):
            raise TypeError("Height should be a number")

        if weight <= 0 or height <= 0:
            raise ValueError("Height and weight should be more than 0")

        bmi = round(weight / (height ** 2), 1)

        return bmi
    
    @staticmethod
    def categorize_bmi(bmi):
        category = (
            "Untergewicht" if bmi < 18.5
            else "Normalgewicht" if bmi < 25.0
            else "Übergewicht" if bmi < 30.0
            else "Adipositas"
        )

        return category
