import unittest
from app import app, WORKBOOK

class WebIntegrationTests(unittest.TestCase):
    def test_views(self):
        with app.test_client() as client:
            for route, sheet, height in (
                ("/", "EVMarketPerformanceInsights", 1350),
                ("/dashboard", "EVMarketPerformanceInsights", 1350),
                ("/story", "EVMarketAnalysisStory", 1500),
            ):
                with self.subTest(route=route):
                    response = client.get(route)
                    self.assertEqual(response.status_code, 200)
                    page = response.get_data(as_text=True)
                    self.assertIn("<tableau-viz", page)
                    self.assertIn(f"https://public.tableau.com/views/{WORKBOOK}/{sheet}", page)
                    self.assertIn(f'height="{height}"', page)
                    self.assertIn('href="/story"', page)

if __name__ == "__main__":
    unittest.main()
