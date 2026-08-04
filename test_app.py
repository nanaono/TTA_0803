import unittest
from app import app, calculate_bmi_details

class BmiTestCase(unittest.TestCase):
    def test_calculate_bmi_details_normal(self):
        # 175cm, 70kg -> BMI = 70 / (1.75^2) = 22.857... -> 22.9 (정상)
        res = calculate_bmi_details(175, 70)
        self.assertTrue(res["success"])
        self.assertEqual(res["bmi"], 22.9)
        self.assertEqual(res["category"], "정상")
        self.assertEqual(res["badge_class"], "normal")

    def test_calculate_bmi_details_overweight(self):
        # 170cm, 70kg -> BMI = 70 / (1.70^2) = 24.22... -> 24.2 (과체중)
        res = calculate_bmi_details(170, 70)
        self.assertTrue(res["success"])
        self.assertEqual(res["bmi"], 24.2)
        self.assertEqual(res["category"], "과체중 (비만 전단계)")

    def test_calculate_bmi_details_invalid_input(self):
        res = calculate_bmi_details(-10, 70)
        self.assertIn("error", res)

    def test_flask_api_endpoint(self):
        tester = app.test_client(self)
        response = tester.post('/api/bmi', json={'height': 180, 'weight': 75})
        self.assertEqual(response.status_code, 200)
        data = response.get_json()
        self.assertTrue(data["success"])
        self.assertEqual(data["bmi"], 23.1)

if __name__ == '__main__':
    unittest.main()
