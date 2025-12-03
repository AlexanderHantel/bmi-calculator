import pytest
from bmi_calculator import BmiCalculator

@pytest.fixture
def bmi_calculator():
    return BmiCalculator()

"""
Equivalence Partioning test cases for BmiCalculator.calculate_bmi()
"""
class TestCalculateBmiEP:

    """TC01 - IEC1 - weight <= 0"""
    def test_calculate_bmi_weight_is_0(self, bmi_calculator):
        weight = 0
        height = 170
        with pytest.raises(ValueError, match="Height and weight should be more than 0"):
            bmi_calculator.calculate_bmi(weight, height)

    """TC02 - IEC2 - height <= 0"""
    def test_calculate_bmi_height_is_0(self, bmi_calculator):
        weight = 75
        height = 0
        with pytest.raises(ValueError, match="Height and weight should be more than 0"):
            bmi_calculator.calculate_bmi(weight, height)

    """TC03 - IEC3 - weight is NaN"""
    def test_calculate_bmi_weight_is_nan(self, bmi_calculator):
        weight = "abc"
        height = 175
        with pytest.raises(TypeError, match="Weight should be a number"):
            bmi_calculator.calculate_bmi(weight, height)

    """TC04 - IEC4 - height is NaN"""
    def test_calculate_bmi_height_is_nan(self, bmi_calculator):
        weight = 75
        height = "abc"
        with pytest.raises(TypeError, match="Height should be a number"):
            bmi_calculator.calculate_bmi(weight, height)

    def test_calculate_bmi_untergewicht(self, bmi_calculator):
        weight = 45.00
        height = 1.75
        expected_bmi = 14.7

        actual_bmi = bmi_calculator.calculate_bmi(weight, height)

        assert actual_bmi == expected_bmi, f"Expected: {expected_bmi}, Actual: {actual_bmi}"

    def test_calculate_bmi_normalgewicht(self, bmi_calculator):
        weight = 70.00
        height = 1.75
        expected_bmi = 22.9
        
        actual_bmi = bmi_calculator.calculate_bmi(weight, height)

        assert actual_bmi == expected_bmi, f"Expected: {expected_bmi}, Actual: {actual_bmi}"

    def test_calculate_bmi_übergewicht(self, bmi_calculator):
        weight = 85.00
        height = 1.75
        expected_bmi = 27.8
        
        actual_bmi = bmi_calculator.calculate_bmi(weight, height)

        assert actual_bmi == expected_bmi, f"Expected: {expected_bmi}, Actual: {actual_bmi}"

    def test_calculate_bmi_adipositas(self, bmi_calculator):
        weight = 100.00
        height = 1.75
        expected_bmi = 32.7
        
        actual_bmi = bmi_calculator.calculate_bmi(weight, height)

        assert actual_bmi == expected_bmi, f"Expected: {expected_bmi}, Actual: {actual_bmi}"

class TestEPCategorizeBMI:

    def test_calculate_bmi_untergewicht(self, bmi_calculator):
        bmi = 14.7
        expected_category = "Untergewicht" 

        actual_category  = bmi_calculator.calculate_bmi(bmi)

        assert actual_category == expected_category, f"Expected: {expected_category}, Actual: {actual_category}"

    def test_calculate_bmi_normalgewicht(self, bmi_calculator):
        bmi = 22.9
        expected_category = "Normalgewicht" 

        actual_category  = bmi_calculator.calculate_bmi(bmi)

        assert actual_category == expected_category, f"Expected: {expected_category}, Actual: {actual_category}"

    def test_calculate_bmi_übergewicht(self, bmi_calculator):
        bmi = 27.8
        expected_category = "Übergewicht" 

        actual_category  = bmi_calculator.calculate_bmi(bmi)

        assert actual_category == expected_category, f"Expected: {expected_category}, Actual: {actual_category}"

    def test_calculate_bmi_adipositas(self, bmi_calculator):
        bmi = 32.7
        expected_category = "Adipositas" 

        actual_category  = bmi_calculator.calculate_bmi(bmi)

        assert actual_category == expected_category, f"Expected: {expected_category}, Actual: {actual_category}"

class TestBVACategorizeBMI:

    def test_categorize_bmi_untergewicht(self, bmi_calculator):
        bmi = 14.7
        expected_category = "Untergewicht" 

        actual_category  = bmi_calculator.calculate_bmi(bmi)

        assert actual_category == expected_category, f"Expected: {expected_category}, Actual: {actual_category}"

    def test_categorize_bmi_normalgewicht(self, bmi_calculator):
        bmi = 22.9
        expected_category = "Normalgewicht" 

        actual_category  = bmi_calculator.calculate_bmi(bmi)

        assert actual_category == expected_category, f"Expected: {expected_category}, Actual: {actual_category}"

    def test_categorize_bmi_übergewicht(self, bmi_calculator):
        bmi = 27.8
        expected_category = "Übergewicht" 

        actual_category  = bmi_calculator.calculate_bmi(bmi)

        assert actual_category == expected_category, f"Expected: {expected_category}, Actual: {actual_category}"

    def test_categorize_bmi_adipositas(self, bmi_calculator):
        bmi = 32.7
        expected_category = "Adipositas" 

        actual_category  = bmi_calculator.calculate_bmi(bmi)

        assert actual_category == expected_category, f"Expected: {expected_category}, Actual: {actual_category}"

