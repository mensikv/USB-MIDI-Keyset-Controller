import storage
import board
import digitalio

# Pokud chcete mít možnost zapisovat z PC i Pico zároveň (nebezpečné), 
# nebo chcete zápis povolit čistě jen pro Pico:
storage.remount("/", readonly=False)

#Abyste mohl data ukládat, musíte vytvořit ve flash paměti (ve stejném adresáři jako code.py) soubor boot.py, který při startu povolí zápis pro mikrokontrolér.
#1. Krok: Vytvořte soubor boot.py
#Vytvořte ve flash paměti soubor s názvem boot.py a vložte do něj následující kód. Tento kód zajistí, že pokud je zařízení připojeno k počítači přes USB, souborový systém je přístupný pro PC (jen pro čtení z pohledu Pico), ale pokud detekuje změnu stavu nebo běží samostatně, umožní zápis kódu. Pro jednoduchost a spolehlivost se nejčastěji používá toto nastavení (pamatujte, že při vývoji nebudete moci do Pico zapisovat soubory z PC, dokud boot.py nesmažete nebo neupravíte pinem):
#Poznámka: Po nahrání boot.py musíte RP2040 tvrdě restartovat (odpojit a připojit).

# po tomto zasahu je filesystem pro PC jen pro cteni, ale Pico tam muze zapisovat JSON
# pokud bych potreboval nejake soubory upravit, tak se prihlasim pomoci PUTTY na COM port s rychlosti 115200
# dam CTRL + C (vyskoci z hlavniho programu) a pak napisu
# import os
# os.remove("boot.py")