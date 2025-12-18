# Regex 

## descrizione problema 
Creare nel linguaggio di programmazione che preferisci (PHP, C#, Java, ...) una classe (ad es. EsprReg) che data una espressione regolare e una stringa valida quest'ultima, ovvero restituisce a video il testo "match" oppure "mismatch".

## richieste
 In particolare si vogliono vedere:  
1. attributi e metodi con gli opportuni modificatori di classe  
2. almeno due metodi di cui uno che riceve in input l'espressione regolare e l'altro che effettua il test per la validazione e restituisce l'output suddetto  
3a. il costruttore della vostra classe (potete anche estenderne una già prevista se preferite) e un'istanza della vostra classe nel main in cui vengono richiamati i metodi di cui sopra  
3b. **in alternativa** potete anche creare una classe di utilità con metodi e proprietà statici e utilizzarla opportunamente nel main in cui vengono richiamati i metodi di cui sopra  
4. codice ben indentato, commentato e modulare (ovvero un file dedicato per ogni parte logica del programma).

## consegna lavoro
_N.B._: **il tutto va versionato in un repository nel vostro GitHub.  
La consegna prevede il link al vostro repository!**  
Non c'è tanto codice da scrivere, fatemi vedere che avete capito entrambi i concetti: versionamento (i vari comandi di git) e espressioni regolari.  
Per domande tecniche sul linguaggio di programmazione scelto chiedete al vostro docente di Informatica che sicuramente è più bravo di me :)

## scelte di sviluppo
Ho scelto di utilizzare il linguaggio _python_ e la versione 3a. Si è fatto riferimento alla documentazione^[[Libreria Python Regex](https://docs.python.org/3/library/re.html)] ufficiale Python.^[linguaggio di programmazione]
[link repository GitHub](https://github.com/NicoloRomagna/Regex) 

### Domande a risposta multipla
1.  **Quale simbolo indica l’inizio della stringa in regex?**
     - [ ]  $
     - [ ] ^ 
	 - [ ]  .
     - [ ] \b
2.  **Quale quantificatore significa “una o più volte”?**
     - [ ] *
     - [ ] + 
     - [ ] ?
     - [ ] {0,1}
3.  **Quale metacarattere in regex rappresenta “qualsiasi cifra” (0–9)?**
	 - [ ] \w
	 - [ ] \s
     - [ ] \d
     - [ ] \b
_Solo una è esatta tra le 4 proposte_
