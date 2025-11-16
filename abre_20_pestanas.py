import time
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.keys import Keys

chrome_options = Options()
chrome_options.add_argument("--disable-blink-features=AutomationControlled")
chrome_options.add_argument("--disable-dev-shm-usage")
chrome_options.add_argument("--no-sandbox")
chrome_options.add_argument('user-agent=Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36')
chrome_options.binary_location = "C:\\Program Files\\Google\\Chrome\\Application\\chrome.exe"

print("\n╔" + "="*50 + "╗")
print("║  ABRIENDO 25 PESTAÑAS DE VOTACIÓN...           ║")
print("╚" + "="*50 + "╝\n")

driver = webdriver.Chrome(options=chrome_options)

print("[*] Abriendo navegador...")
driver.get("https://www.tvazteca.com/aztecauno/la-granja-vip/vota")

print("[*] Abriendo 25 pestañas...")

for i in range(1, 25):
    driver.execute_script("window.open('https://www.tvazteca.com/aztecauno/la-granja-vip/vota', '_blank');")
    print(f"[✓] Pestaña {i+1}/25 abierta")
    time.sleep(0.2)

print("\n╔" + "="*50 + "╗")
print("║  ✓ ¡25 PESTAÑAS ABIERTAS!                     ║")
print("║                                                ║")
print("║  Ahora puedes votar en cada pestaña.          ║")
print("║  Cierra el navegador cuando termines.         ║")
print("╚" + "="*50 + "╝\n")

# Mantener el navegador abierto indefinidamente
while True:
    time.sleep(1)
