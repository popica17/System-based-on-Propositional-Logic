# Medical Diagnosis System

## Descriere

Acest proiect implementeaza un sistem expert de diagnostic medical bazat pe logica propozitionala. Sistemul utilizeaza doi algoritmi fundamentali de inferenta - Forward Chaining si Backward Chaining - pentru a deduce diagnostice medicale pe baza simptomelor introduse de utilizator.

Aplicatia poate diagnostica 10 afectiuni medicale comune: gripa, raceala, COVID-19, alergii, bronsita, pneumonie, intoxicatie alimentara, migrena, sinuzita si gastroenterita. Baza de cunostinte contine 20 de simptome si aproximativ 20 de reguli medicale care leaga simptomele de diagnostice.

## Algoritmi Utilizati

**Forward Chaining** - Acest algoritm porneste de la faptele cunoscute (simptomele pacientului) si aplica regulile disponibile in mod iterativ pentru a deduce noi concluzii. Procesul continua pana cand nu mai pot fi deduse informatii noi. De exemplu, daca utilizatorul introduce simptomele "fever", "cough", "muscle_pain" si "fatigue", algoritmul va aplica regula care spune ca aceste simptome indica gripa si va adauga "flu" in lista de diagnostice.

**Backward Chaining** - Spre deosebire de Forward Chaining, acest algoritm porneste de la o concluzie (un diagnostic) si incearca sa o dovedeasca cautand recursiv dovezi pentru premisele necesare. Utilizatorul selecteaza un diagnostic si algoritmul verifica daca simptomele introduse pot sustine acel diagnostic. Procesul creeaza un lant de dovada care arata cum se ajunge la concluzie.

## Tehnologii si Implementare

Proiectul este scris integral in **Python 3** si nu necesita librarii externe, folosind doar module standard (`typing`, `datetime`). 

Arhitectura este organizata pe patru module principale:

- `propositional_logic.py` - Contine clasele fundamentale: `Proposition` (reprezentari propozitii), `Rule` (reguli de inferenta cu antecedente si consecvente) si `KnowledgeBase` (baza de cunostinte care stocheaza fapte, reguli si propozitii)

- `inference_engine.py` - Implementeaza cei doi algoritmi de inferenta. Clasa `ForwardChaining` aplica regulile iterativ pentru a deduce noi fapte, iar clasa `BackwardChaining` foloseste recursivitate pentru a dovedi ipoteze

- `medical_diagnosis.py` - Defineste baza de cunostinte medicala cu toate simptomele, diagnosticele si regulile. Clasa `MedicalDiagnosisSystem` coordoneaza procesul de diagnostic folosind cei doi algoritmi

- `main.py` - Interfata utilizator cu meniu interactiv care permite selectarea simptomelor, rularea diagnosticului si exportul rapoartelor

## Utilizare

Pentru a rula aplicatia:

```bash
python main.py
```

Utilizatorul selecteaza simptomele din lista, apoi alege modul de diagnostic (Forward sau Backward Chaining). Sistemul afiseaza procesul de inferenta pas cu pas si diagnosticele finale. Exista si optiunea de export a raportului medical complet intr-un fisier text.

## Note

Acest sistem este un proiect educational pentru demonstrarea logicii propozitionale si a algoritmilor de inferenta. Nu trebuie utilizat pentru diagnostice medicale reale.
