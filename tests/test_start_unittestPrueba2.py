import unittest
import time
from selenium import webdriver
from selenium.webdriver.common.by import By

class PruebasDivididas(unittest.TestCase):
    
    def setUp(self):
        self.driver = webdriver.Edge()
        self.driver.maximize_window()
        self.driver.get("https://arielarcentales.github.io/PaginaPruebas/")
    
    def test_A_ValidarTitulo(self):
        titulo = self.driver.title
        self.assertTrue(len(titulo) > 0)
        time.sleep(5)

    def test_B_ValidarInput(self):
        try:
            elem = self.driver.find_element(By.TAG_NAME, "input")
            print("Input encontrado")
        except:
            print("Input no encontrado")
        time.sleep(5)

    def tearDown(self):
        self.driver.quit()

if __name__ == "__main__":
    unittest.main()