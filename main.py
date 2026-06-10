# Importăm clasele datetime și timedelta din modulul datetime pentru lucrul cu date și ore
from datetime import datetime, timedelta

# ─── LOGGING ─────────────────────────────────────────────────────
# Definim funcția log care primește un mesaj ca parametru
def log(mesaj):
    # Docstring: explică scopul funcției - scrie în fișier și afișează pe ecran
    """Scrie în fișierul de log și afișează pe ecran."""
    # Deschidem fișierul "pacienti.log" în modul append ("a") cu encoding UTF-8
    with open("pacienti.log", "a", encoding="utf-8") as f:
        # Creăm un timestamp formatat ca "zi.lună.an oră:minut:secundă"
        timestamp = datetime.now().strftime("%d.%m.%Y %H:%M:%S")
        # Scriem în fișier timestamp-ul și mesajul, urmate de newline
        f.write(f"[{timestamp}] {mesaj}\n")
    # Afișăm mesajul și în consolă
    print(mesaj)


# ─── CLASE ───────────────────────────────────────────────────────
# Definim clasa Tratament pentru a reprezenta un medicament prescris
class Tratament:
    # Constructorul clasei - primește numele, doza, intervalul în ore și numărul de zile
    def __init__(self, nume, doza, interval_ore, nr_zile):
        # Salvăm numele medicamentului ca atribut al instanței
        self.nume = nume
        # Salvăm doza (ex: "500mg") ca atribut
        self.doza = doza
        # Salvăm intervalul dintre administrări în ore
        self.interval_ore = interval_ore
        # Salvăm durata tratamentului în zile
        self.nr_zile = nr_zile
        # Inițializăm o listă goală pentru a ține evidența administrărilor
        self.istoric = []

    # Metodă pentru a înregistra administrarea medicamentului
    def administreaza(self):
        # Obținem data și ora curentă
        acum = datetime.now()
        # Adăugăm momentul administrării în lista istoric
        self.istoric.append(acum)
        # Logăm administrarea cu emoji și detalii
        log(f"✅ {self.nume} ({self.doza}) administrat")


# Definim clasa Pacient pentru a reprezenta un pacient și tratamentele sale
class Pacient:
    # Constructorul clasei - primește doar numele pacientului
    def __init__(self, nume):
        # Salvăm numele pacientului
        self.nume = nume
        # Inițializăm o listă goală pentru tratamentele pacientului
        self.tratamente = []
        # Logăm crearea unui nou pacient
        log(f"👤 Pacient nou: {nume}")

    # Metodă pentru a adăuga un tratament în lista pacientului
    def adauga_tratament(self, tratament):
        # Adăugăm obiectul Tratament în listă
        self.tratamente.append(tratament)
        # Logăm adăugarea tratamentului cu detalii
        log(f"➕ {self.nume}: tratament adăugat - {tratament.nume} {tratament.doza}")

    # Metodă pentru a afișa un raport cu toate tratamentele
    def raport(self):
        # Afișăm header-ul raportului cu numele pacientului
        print(f"\n📊 Raport pentru {self.nume}:")
        # Iterăm prin fiecare tratament din listă
        for t in self.tratamente:
            # Afișăm detaliile tratamentului: nume, doză, interval și numărul de administrări
            print(f"  💊 {t.nume} | {t.doza} | la {t.interval_ore}h | {len(t.istoric)} administrări")


# ─── PROGRAM PRINCIPAL ───────────────────────────────────────────
# Verificăm dacă scriptul este rulat direct 
if __name__ == "__main__":
    # Afișăm titlul aplicației
    print("🏥 ASISTENT MEDICAL\n")
    
    # Citim numele pacientului de la tastatură
    nume = input("Numele pacientului: ")
    # Creăm un obiect Pacient cu numele introdus
    pacient = Pacient(nume)
    
    # Adaugă tratamente - buclă infinită până utilizatorul scrie "stop"
    while True:
        # Citim numele medicamentului sau comanda de oprire
        med = input("\nMedicament (sau 'stop' pentru a termina): ")
        # Verificăm dacă utilizatorul vrea să termine adăugarea
        if med.lower() == "stop":
            # Ieșim din bucla de adăugare tratamente
            break
        
        # Citim doza medicamentului
        doza = input("Doza: ")
        # Citim intervalul în ore și îl convertim la întreg
        interval = int(input("Interval ore: "))
        # Citim numărul de zile și îl convertim la întreg
        zile = int(input("Număr zile: "))
        
        # Creăm un nou Tratament și îl adăugăm pacientului
        pacient.adauga_tratament(Tratament(med, doza, interval, zile))
    
    # Meniu simplu - buclă infinită pentru interacțiune
    while True:
        # Afișăm opțiunile disponibile
        print("\n1. Administrează  2. Raport  3. Ieșire")
        # Citim opțiunea utilizatorului
        opt = input("Opțiune: ")
        
        # Dacă utilizatorul alege opțiunea 1 (administrare)
        if opt == "1":
            # Afișăm lista de tratamente cu index (începând de la 1)
            for i, t in enumerate(pacient.tratamente, 1):
                # Afișăm numărul și numele fiecărui tratament
                print(f"  {i}. {t.nume}")
            # Citim indexul ales și scădem 1 (pentru indexare de la 0)
            idx = int(input("Număr: ")) - 1
            # Verificăm dacă indexul este valid
            if 0 <= idx < len(pacient.tratamente):
                # Apelăm metoda de administrare pentru tratamentul selectat
                pacient.tratamente[idx].administreaza()
        
        # Dacă utilizatorul alege opțiunea 2 (raport)
        elif opt == "2":
            # Apelăm metoda raport pentru a afișa statisticile
            pacient.raport()
        
        # Dacă utilizatorul alege opțiunea 3 (ieșire)
        elif opt == "3":
            # Logăm închiderea sesiunii
            log(f"👋 Sesiune închisă pentru {pacient.nume}")
            # Ieșim din bucla meniului principal
            break
