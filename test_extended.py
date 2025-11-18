"""
Test complet pentru sistemul medical extins
"""

from medical_diagnosis import MedicalDiagnosisSystem
from datetime import datetime

print("=" * 70)
print("  TEST COMPLET - SISTEM MEDICAL EXTINS")
print("=" * 70)

system = MedicalDiagnosisSystem()

# Statistici sistem
all_symptoms = [p for p in system.kb.propositions.keys() 
                if p not in ["flu", "cold", "covid", "allergies", "bronchitis", 
                           "pneumonia", "food_poisoning", "migraine", 
                           "sinusitis", "gastroenteritis"]]
all_diseases = ["flu", "cold", "covid", "allergies", "bronchitis", 
                "pneumonia", "food_poisoning", "migraine", 
                "sinusitis", "gastroenteritis"]

print(f"\n📊 STATISTICI SISTEM:")
print(f"  • Simptome: {len(all_symptoms)}")
print(f"  • Boli: {len(all_diseases)}")
print(f"  • Reguli: {len(system.kb.rules)}")

# TEST 1: Pneumonie
print("\n" + "=" * 70)
print("TEST 1: Pneumonie")
print("=" * 70)
symptoms = ["fever", "cough", "chest_pain", "difficulty_breathing"]
print(f"Simptome: {symptoms}")
result = system.diagnose_forward(symptoms)
print(f"Diagnostice: {result['diagnoses']}")

# TEST 2: Alergii
print("\n" + "=" * 70)
print("TEST 2: Alergii")
print("=" * 70)
symptoms = ["sneezing", "watery_eyes", "runny_nose"]
print(f"Simptome: {symptoms}")
result = system.diagnose_forward(symptoms)
print(f"Diagnostice: {result['diagnoses']}")

# TEST 3: Intoxicație alimentară
print("\n" + "=" * 70)
print("TEST 3: Intoxicație Alimentară")
print("=" * 70)
symptoms = ["nausea", "vomiting", "diarrhea"]
print(f"Simptome: {symptoms}")
result = system.diagnose_forward(symptoms)
print(f"Diagnostice: {result['diagnoses']}")

# TEST 4: COVID-19 cu pierdere miros/gust
print("\n" + "=" * 70)
print("TEST 4: COVID-19 (cu pierdere miros/gust)")
print("=" * 70)
symptoms = ["fever", "loss_of_smell", "loss_of_taste"]
print(f"Simptome: {symptoms}")
result = system.diagnose_forward(symptoms)
print(f"Diagnostice: {result['diagnoses']}")

# TEST 5: Sinuzită
print("\n" + "=" * 70)
print("TEST 5: Sinuzită")
print("=" * 70)
symptoms = ["headache", "stuffy_nose", "fever"]
print(f"Simptome: {symptoms}")
result = system.diagnose_forward(symptoms)
print(f"Diagnostice: {result['diagnoses']}")

# TEST 6: Backward Chaining - Verificare Pneumonie
print("\n" + "=" * 70)
print("TEST 6: Backward Chaining - Verificare Pneumonie")
print("=" * 70)
symptoms = ["fever", "cough", "chest_pain", "difficulty_breathing"]
result = system.verify_diagnosis_backward(symptoms, "pneumonia")
print(f"Poate fi dovedit: {result['can_prove']}")
print("Pași de verificare:")
for step in result["proof_chain"][:5]:  # Primii 5 pași
    print(f"  {step}")

# TEST 7: Export Raport (simulare)
print("\n" + "=" * 70)
print("TEST 7: Export Raport")
print("=" * 70)
symptoms = ["fever", "cough", "muscle_pain", "fatigue"]
result = system.diagnose_forward(symptoms)

timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
filename = f"test_report_{timestamp}.txt"

with open(filename, 'w', encoding='utf-8') as f:
    f.write("RAPORT TEST DIAGNOSTIC\n")
    f.write("=" * 70 + "\n\n")
    f.write(f"Data: {datetime.now().strftime('%d/%m/%Y %H:%M:%S')}\n\n")
    f.write(f"Simptome: {symptoms}\n")
    f.write(f"Diagnostice: {result['diagnoses']}\n\n")
    f.write("Lanț inferență:\n")
    for step in result["inference_chain"]:
        f.write(f"  {step}\n")

print(f"✅ Raport salvat: {filename}")

print("\n" + "=" * 70)
print("✅ TOATE TESTELE COMPLETE!")
print("=" * 70)
