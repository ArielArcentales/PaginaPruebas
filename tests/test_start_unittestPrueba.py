import unittest
import time
from selenium import webdriver
from selenium.webdriver.common.by import By

class FindByIdName(unittest.TestCase):
    
    def setUp(self):
        self.driver = webdriver.Edge()
        self.driver.maximize_window()
        self.driver.get("https://arielarcentales.github.io/PaginaPruebas/")
        self.driver.implicitly_wait(10)
    
    def testIdName(self):
        driver = self.driver
        
        try:
            elemento = driver.find_element(By.ID, "noImportante")
            print("El elemento by ID fue encontrado")
        except:
            print("El elemento by ID NO fue encontrado")

        try:
            elemento2 = driver.find_element(By.NAME, "ultimo")
            print("El elemento by NAME fue encontrado")
        except:
            print("El elemento by NAME NO fue encontrado")
            
        time.sleep(5)

    def tearDown(self):
        self.driver.quit()

if __name__ == "__main__":
    unittest.main()