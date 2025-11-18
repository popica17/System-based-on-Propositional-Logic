from typing import Set, List, Dict

class Proposition:
    def __init__(self, name: str, description: str = ""):
        self.name = name
        self.description = description
        
    def __repr__(self):
        return f"Proposition({self.name})"
    
    def __eq__(self, other):
        return isinstance(other, Proposition) and self.name == other.name
    
    def __hash__(self):
        return hash(self.name)
    
class Rule:
    def __init__(self, antecedents: List[str], consequent: str, description: str = "", confidence: float = 1.0):
        self.antecedents = set(antecedents)
        self.consequent = consequent
        self.description = description
        self.confidence = confidence    
        
    def can_fire(self, facts: Set[str]) -> bool:
        return self.antecedents.issubset(facts)
        
    def __repr__(self):
        antr_str = "AND".join(self.antecedents)
        return f"Rule: IF {antr_str} THEN {self.consequent} (confidence: {self.confidence})"
        
class KnowledgeBase:
    def __init__(self):
        self.facts =set ()
        self.rules = []
        self.propositions = {}
        self.inference_chain = []
     
    def add_proposition(self,name: str, description: str =""):
        self.propositions[name] = Proposition(name, description)

    def add_fact(self, fact_name: str):
        if fact_name not in self.propositions:
            self.add_proposition(fact_name)
        self.facts.add(fact_name)
        self.inference_chain.append (f"[FACT]{fact_name}")

    def add_rule(self, antecedents: List[str],consequent: str, description: str= "", confidence: float=1.0):
        rule= Rule(antecedents, consequent, description, confidence)
        self.rules.append(rule)

        for prop in antecedents + [consequent]:
            if prop not in self.propositions:
                self.add_proposition(prop) 

           