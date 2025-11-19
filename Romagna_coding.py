import re

class EsprReg:
    def __init__(self, pattern):
        """Costruttore che inizializza l'espressione regolare."""
        self.pattern = pattern

    def set_pattern(self, pattern):
        """Metodo per impostare una nuova espressione regolare."""
        self.pattern = pattern

    def validate(self, stringa):
        """Metodo che verifica se la stringa corrisponde all'espressione regolare.
        Restituisce esattamente 'match' oppure 'mismatch'."""
        if re.fullmatch(self.pattern, stringa):
            return "match"
        else:
            return "mismatch"


if __name__ == "__main__":
    #7 espressioni 
    patterns = {
        "data_italiana": r"(0[1-9]|[1-2]\d|3[0-1])\/(0[1-9]|1[0-2])\/(20[0-5][0-5])",
        "data_americana": r"(0[1-9]|1[0-9]|2[0-9]|3[0-1])\-(0[1-9]|[1-2]\d|3[0-1])\-(20[0-5][0-5])",
        "ipv4": r"(1[0-9][0-9]|2[0-5][0-5])\.(1[0-9][0-9]|2[0-5][0-5])\.(1[0-9][0-9]|2[0-5][0-5])\.(1[0-9][0-9]|2[0-5][0-5])",
        "codice_fiscale": r"[A-Z]{6}\d{2}[ABCDEFGHIJKLMNOPQRSTUVWXYZ]\d{2}[A-Z]\d{3}[A-Z]",
        "iban": r"IT([0-9][0-9])([A-Z])([0-9]{5})([0-9]{5})([0-9]{12})",
        "url_https": r"https:\/\/([A-Za-z0-9])+\.([A-Za-z]{2,})\.([\w.\-?%&=]*)?",
        "classe_scuola": r"[1-5][ABCEGHIJKLMNOPQRST]"
    }

    #Esempi (uno match e uno mismatch)
    esempi = {
        "data_italiana": ("31/12/2055", "32/13/1999"),
        "data_americana": ("12-31-2055", "13-32-1999"),
        "ipv4": ("192.168.100.255", "99.168.100.255"),
        "codice_fiscale": ("RSSMRA85M01H501U", "TMRNFLP85M01H501U"),
        "iban": ("IT60A1234512345123456789012", "ITXXA1234512345123456789012"),
        "url_https": ("https://sub1.com.it", "http://example.com"), 
        "classe_scuola": ("5J", "6B")
    }

    espr = EsprReg("") 

    #Stampo i risultati
    for key, pattern in patterns.items():
        espr.set_pattern(pattern)
        esempio_valido, esempio_non_valido = esempi.get(key, ("", ""))
        print(f"--- Pattern: {key} ---")
        print(f"Regex: {pattern}")
        print(f"Esempio valido: {esempio_valido} -> {espr.validate(esempio_valido)}")
        print(f"Esempio non valido: {esempio_non_valido} -> {espr.validate(esempio_non_valido)}\n")