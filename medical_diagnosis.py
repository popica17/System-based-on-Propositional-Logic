from propositional_logic import KnowledgeBase
from inference_engine import ForwardChaining, BackwardChaining


def create_medical_knowledge_base() -> KnowledgeBase:
    kb = KnowledgeBase()
    
    # ========== SIMPTOME (Mai multe adăugate!) ==========
    kb.add_proposition("fever", "Patient has fever >38°C")
    kb.add_proposition("cough", "Patient has persistent cough")
    kb.add_proposition("sore_throat", "Patient has sore throat")
    kb.add_proposition("runny_nose", "Patient has runny nose")
    kb.add_proposition("headache", "Patient has headache")
    kb.add_proposition("muscle_pain", "Patient has muscle pain")
    kb.add_proposition("fatigue", "Patient feels tired")
    
    # Simptome noi adăugate:
    kb.add_proposition("difficulty_breathing", "Patient has trouble breathing")
    kb.add_proposition("chest_pain", "Patient has chest pain")
    kb.add_proposition("nausea", "Patient feels nauseous")
    kb.add_proposition("vomiting", "Patient is vomiting")
    kb.add_proposition("diarrhea", "Patient has diarrhea")
    kb.add_proposition("sneezing", "Patient is sneezing frequently")
    kb.add_proposition("watery_eyes", "Patient has watery eyes")
    kb.add_proposition("skin_rash", "Patient has skin rash")
    kb.add_proposition("loss_of_smell", "Patient lost sense of smell")
    kb.add_proposition("loss_of_taste", "Patient lost sense of taste")
    kb.add_proposition("chills", "Patient has chills")
    kb.add_proposition("sweating", "Patient is sweating excessively")
    kb.add_proposition("stuffy_nose", "Patient has stuffy/blocked nose")
    
    # ========== DIAGNOSTICE (Mai multe boli adăugate!) ==========
    kb.add_proposition("flu", "Diagnosis: Influenza (Flu)")
    kb.add_proposition("cold", "Diagnosis: Common Cold")
    kb.add_proposition("covid", "Diagnosis: Possible COVID-19")
    
    # Boli noi adăugate:
    kb.add_proposition("allergies", "Diagnosis: Seasonal Allergies")
    kb.add_proposition("bronchitis", "Diagnosis: Bronchitis")
    kb.add_proposition("pneumonia", "Diagnosis: Possible Pneumonia")
    kb.add_proposition("food_poisoning", "Diagnosis: Food Poisoning")
    kb.add_proposition("migraine", "Diagnosis: Migraine")
    kb.add_proposition("sinusitis", "Diagnosis: Sinus Infection")
    kb.add_proposition("gastroenteritis", "Diagnosis: Gastroenteritis (Stomach Flu)")
    
    # ========== REGULI DE DIAGNOSTIC (Mai multe reguli!) ==========
    
    # Reguli pentru Gripă (Flu)
    kb.add_rule(
        antecedents=["fever", "cough", "muscle_pain", "fatigue"],
        consequent="flu",
        description="Classic flu symptoms",
        confidence=0.85
    )
    
    kb.add_rule(
        antecedents=["fever", "headache", "muscle_pain", "chills"],
        consequent="flu",
        description="Flu with chills",
        confidence=0.80
    )
    
    # Reguli pentru Răceală (Cold)
    kb.add_rule(
        antecedents=["runny_nose", "sore_throat", "cough"],
        consequent="cold",
        description="Common cold symptoms",
        confidence=0.80
    )
    
    kb.add_rule(
        antecedents=["sneezing", "stuffy_nose", "sore_throat"],
        consequent="cold",
        description="Cold with nasal symptoms",
        confidence=0.75
    )
    
    # Reguli pentru COVID-19
    kb.add_rule(
        antecedents=["fever", "cough", "fatigue"],
        consequent="covid",
        description="COVID-19 basic symptoms",
        confidence=0.70
    )
    
    kb.add_rule(
        antecedents=["fever", "loss_of_smell", "loss_of_taste"],
        consequent="covid",
        description="COVID-19 with loss of smell/taste",
        confidence=0.90
    )
    
    kb.add_rule(
        antecedents=["fever", "cough", "difficulty_breathing"],
        consequent="covid",
        description="COVID-19 with breathing difficulty",
        confidence=0.85
    )
    
    # Reguli pentru Alergii (Allergies)
    kb.add_rule(
        antecedents=["sneezing", "watery_eyes", "runny_nose"],
        consequent="allergies",
        description="Typical allergy symptoms",
        confidence=0.90
    )
    
    kb.add_rule(
        antecedents=["watery_eyes", "sneezing", "stuffy_nose", "skin_rash"],
        consequent="allergies",
        description="Allergies with skin reaction",
        confidence=0.85
    )
    
    # Reguli pentru Bronșită (Bronchitis)
    kb.add_rule(
        antecedents=["cough", "chest_pain", "difficulty_breathing"],
        consequent="bronchitis",
        description="Bronchitis with chest symptoms",
        confidence=0.75
    )
    
    kb.add_rule(
        antecedents=["cough", "fatigue", "chest_pain"],
        consequent="bronchitis",
        description="Chronic cough with fatigue",
        confidence=0.70
    )
    
    # Reguli pentru Pneumonie (Pneumonia)
    kb.add_rule(
        antecedents=["fever", "cough", "chest_pain", "difficulty_breathing"],
        consequent="pneumonia",
        description="Pneumonia symptoms",
        confidence=0.80
    )
    
    kb.add_rule(
        antecedents=["fever", "chills", "chest_pain", "cough"],
        consequent="pneumonia",
        description="Pneumonia with chills",
        confidence=0.75
    )
    
    # Reguli pentru Intoxicație Alimentară (Food Poisoning)
    kb.add_rule(
        antecedents=["nausea", "vomiting", "diarrhea"],
        consequent="food_poisoning",
        description="Classic food poisoning",
        confidence=0.85
    )
    
    kb.add_rule(
        antecedents=["nausea", "vomiting", "diarrhea", "fever"],
        consequent="food_poisoning",
        description="Food poisoning with fever",
        confidence=0.80
    )
    
    # Reguli pentru Migrenă (Migraine)
    kb.add_rule(
        antecedents=["headache", "nausea", "fatigue"],
        consequent="migraine",
        description="Migraine headache",
        confidence=0.75
    )
    
    # Reguli pentru Sinuzită (Sinusitis)
    kb.add_rule(
        antecedents=["headache", "stuffy_nose", "sore_throat"],
        consequent="sinusitis",
        description="Sinus infection symptoms",
        confidence=0.80
    )
    
    kb.add_rule(
        antecedents=["headache", "stuffy_nose", "fever"],
        consequent="sinusitis",
        description="Sinusitis with fever",
        confidence=0.75
    )
    
    # Reguli pentru Gastroenterită (Gastroenteritis)
    kb.add_rule(
        antecedents=["diarrhea", "nausea", "fatigue"],
        consequent="gastroenteritis",
        description="Stomach flu symptoms",
        confidence=0.80
    )
    
    kb.add_rule(
        antecedents=["vomiting", "diarrhea", "fever"],
        consequent="gastroenteritis",
        description="Gastroenteritis with fever",
        confidence=0.75
    )
    
    return kb

class MedicalDiagnosisSystem:
    def __init__(self):
        self.kb = create_medical_knowledge_base()
        self.forward_chaining = ForwardChaining(self.kb)
        self.backward_chaining = BackwardChaining(self.kb)

    def diagnose_forward(self, symptoms: list ) -> dict:
        self.kb.facts.clear()
        self.kb.inference_chain.clear()

        for symptom in symptoms:
            if symptom in self.kb.propositions:
                self.kb.add_fact(symptom)
        
        all_facts = self.forward_chaining.infer()

        symptom_set = set(symptoms)
        diagnoses = [fact for fact in all_facts if fact not in symptom_set]

        return {
            "diagnoses": diagnoses,
            "inference_chain": self.kb.inference_chain
        }
    
    def verify_diagnosis_backward(self, symptoms: list, target_diagnosis: str) -> dict:
        self.backward_chaining.reset()

        self.kb.facts.clear()
        self.kb.inference_chain.clear()

        for symptom in symptoms:
            if symptom in self.kb.propositions:
                self.kb.add_fact(symptom)

        result = self.backward_chaining.prove_goal(target_diagnosis)

        return {
            "can_prove": result,
            "diagnosis": target_diagnosis,
            "proof_chain": self.backward_chaining.proof_chain
        }

