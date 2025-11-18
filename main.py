from medical_diagnosis import MedicalDiagnosisSystem
from datetime import datetime

def print_header(text):
    print("\n" + "=" * 70)
    print(f"  {text}")
    print("=" * 70)

def select_symptoms(system):
    all_symptoms = [
        prop for prop in system.kb.propositions.keys()
        if prop not in ["flu", "cold", "covid", "allergies", "bronchitis", 
                       "pneumonia", "food_poisoning", "migraine", 
                       "sinusitis", "gastroenteritis"]
    ]
    
    print("\n📋 Simptome disponibile:")
    for i, symptom in enumerate(sorted(all_symptoms), 1):
        desc = system.kb.propositions[symptom].description
        print(f"  {i}. {symptom.replace('_', ' ').title()}")
    
    print("\n💡 Introdu numerele simptomelor separate prin virgula (ex: 1,3,5)")
    print("   sau scrie 'exit' pentru a iesi")
    
    user_input = input("➤ ").strip()
    
    if user_input.lower() == "exit":
        return None
    
    selected = []
    for num in user_input.split(","):
        try:
            idx = int(num.strip()) - 1
            if 0 <= idx < len(all_symptoms):
                selected.append(sorted(all_symptoms)[idx])
        except:
            pass
    
    return selected

def forward_chaining_mode(system):
    print_header("FORWARD CHAINING - Diagnostic")
    
    symptoms = select_symptoms(system)
    if not symptoms:
        return
    
    print(f"\n✅ Simptome selectate: {[s.replace('_', ' ').title() for s in symptoms]}")
    
    result = system.diagnose_forward(symptoms)
    
    print("\n📋 Proces de inferenta:")
    for step in result["inference_chain"]:
        print(f"  {step}")
    
    print("\n🏥 DIAGNOSTICE:")
    if result["diagnoses"]:
        for diag in result["diagnoses"]:
            desc = system.kb.propositions[diag].description
            print(f"  ✓ {desc}")
    else:
        print("  ℹ️  Nu s-a gasit niciun diagnostic specific.")

def backward_chaining_mode(system):
    print_header("BACKWARD CHAINING - Verificare Diagnostic")
    
    symptoms = select_symptoms(system)
    if not symptoms:
        return
    
    print(f"\n✅ Simptome selectate: {[s.replace('_', ' ').title() for s in symptoms]}")
    
    # Afisam diagnosticele posibile
    all_diagnoses = ["flu", "cold", "covid", "allergies", "bronchitis", 
                    "pneumonia", "food_poisoning", "migraine", 
                    "sinusitis", "gastroenteritis"]
    
    print("\n🎯 Diagnostice disponibile:")
    for i, diag in enumerate(all_diagnoses, 1):
        desc = system.kb.propositions[diag].description
        print(f"  {i}. {desc}")
    
    print("\n💡 Alege numarul diagnosticului de verificat:")
    try:
        choice = int(input("➤ ").strip())
        if 1 <= choice <= len(all_diagnoses):
            target = all_diagnoses[choice - 1]
            
            result = system.verify_diagnosis_backward(symptoms, target)
            
            print("\n📋 Lant de dovada:")
            for step in result["proof_chain"]:
                print(f"  {step}")
            
            if result["can_prove"]:
                print(f"\n✅ REZULTAT: Diagnosticul '{system.kb.propositions[target].description}' POATE FI DOVEDIT!")
            else:
                print(f"\n❌ REZULTAT: Diagnosticul '{system.kb.propositions[target].description}' NU POATE FI DOVEDIT!")
        else:
            print("\n⚠️  Optiune invalida!")
    except:
        print("\n⚠️  Input invalid!")

def export_report_mode(system):
    print_header("EXPORT RAPORT")
    
    symptoms = select_symptoms(system)
    if not symptoms:
        return
    
    print(f"\n✅ Simptome selectate: {[s.replace('_', ' ').title() for s in symptoms]}")
    
    # Rulam diagnosticul
    result = system.diagnose_forward(symptoms)
    
    # Cream numele fisierului
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    filename = f"diagnostic_report_{timestamp}.txt"
    
    # Scriem raportul
    with open(filename, 'w', encoding='utf-8') as f:
        f.write("=" * 70 + "\n")
        f.write("  RAPORT DIAGNOSTIC MEDICAL\n")
        f.write("=" * 70 + "\n\n")
        f.write(f"Data: {datetime.now().strftime('%d/%m/%Y %H:%M:%S')}\n\n")
        
        f.write("SIMPTOME RAPORTATE:\n")
        f.write("-" * 70 + "\n")
        for symptom in symptoms:
            desc = system.kb.propositions[symptom].description
            f.write(f"  • {symptom.replace('_', ' ').title()}: {desc}\n")
        
        f.write("\n\nPROCES DE INFERENTA:\n")
        f.write("-" * 70 + "\n")
        for step in result["inference_chain"]:
            f.write(f"  {step}\n")
        
        f.write("\n\nDIAGNOSTICE:\n")
        f.write("-" * 70 + "\n")
        if result["diagnoses"]:
            for diag in result["diagnoses"]:
                desc = system.kb.propositions[diag].description
                f.write(f"  ✓ {desc}\n")
        else:
            f.write("  ℹ️  Nu s-a gasit niciun diagnostic specific.\n")
        
        f.write("\n" + "=" * 70 + "\n")
        f.write("  NOTA: Acest raport este generat automat.\n")
        f.write("  Consultati un medic pentru diagnostic medical profesional.\n")
        f.write("=" * 70 + "\n")
    
    print(f"\n✅ Raportul a fost salvat in: {filename}")
    print(f"📄 Locatie: {filename}")

def main_menu():
    system = MedicalDiagnosisSystem()
    
    while True:
        print_header("SISTEM DE DIAGNOSTIC MEDICAL")
        print("\n1. 🔬 Diagnostic cu Forward Chaining")
        print("2. 🔍 Verificare diagnostic cu Backward Chaining")
        print("3. 📊 Export raport")
        print("4. ❌ Iesire")
        
        choice = input("\n➤ Alege optiunea (1-4): ").strip()
        
        if choice == '1':
            forward_chaining_mode(system)
        elif choice == '2':
            backward_chaining_mode(system)
        elif choice == '3':
            export_report_mode(system)
        elif choice == '4':
            print("\n👋 La revedere!")
            break
        else:
            print("\n⚠️  Optiune invalida!")
        
        input("\nApasa Enter pentru a continua...")

if __name__ == "__main__":
    main_menu()
