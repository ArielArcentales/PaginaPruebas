import unittest
import time
from selenium import webdriver
from selenium.webdriver.common.by import By

class PruebasAvanzadas(unittest.TestCase):
    
    def setUp(self):
        self.driver = webdriver.Edge()
        self.driver.maximize_window()
        self.driver.get("https://arielarcentales.github.io/PaginaPruebas/")
        self.driver.implicitly_wait(10)

    def test_NavegarYEscribir(self):
        driver = self.driver
        
        try:
            link = driver.find_element(By.PARTIAL_LINK_TEXT, "Pagina")
            link.click()
        except:
            pass

        time.sleep(4)

        try:
            campo = driver.find_element(By.TAG_NAME, "input")
            campo.clear()
            campo.send_keys("Laboratorio Completado")
        except:
            pass

        time.sleep(8)

    def tearDown(self):
        self.driver.quit()

if __name__ == "__main__":
    unittest.main()