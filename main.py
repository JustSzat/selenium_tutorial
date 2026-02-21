from selenium.webdriver import Chrome
from time import sleep

# Stworzenie instancji klasy Chrome
# (to otworzy przegladarke)
driver = Chrome()
# Otwarcie strony
driver.get("http://www.google.com")
# Maksymalizacja okna
driver.maximize_window()
sleep(5)
driver.quit()