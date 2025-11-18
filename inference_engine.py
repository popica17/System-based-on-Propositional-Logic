from typing import Set, List
from propositional_logic import KnowledgeBase, Rule

class ForwardChaining:
    
    
    def __init__(self, knowledge_base: KnowledgeBase):
        self.kb = knowledge_base

    def infer(self,max_iterations: int = 100) -> Set[str]:
        iteration = 0 
        while iteration < max_iterations:
            iteration += 1
            new_facts_derived = False

            for rule in self.kb.rules:
                if rule.can_fire(self.kb.facts) and rule.consequent  not in self.kb.facts:
                    self.kb.facts.add(rule.consequent)

                    ant_str = " AND ".join(rule.antecedents)
                    inference_log = f"[INFERRED] {rule.consequent} (from: {ant_str})"
                    self.kb.inference_chain.append(inference_log)

                    new_facts_derived = True 

            if not new_facts_derived:
                    break

        return self.kb.facts.copy()
    
class BackwardChaining:


     def __init__(self, knowledge_base: KnowledgeBase):
          self.kb =  knowledge_base
          self.proved_goals = set()
          self.proof_chain = []

     def prove_goal(self, goal: str, depth: int = 0, max_depth: int = 50) -> bool: 
        indent = "  " * depth
        if goal in self.kb.facts:
             self.proof_chain.append(f"{indent}✓ {goal} is a known fact") 
             self.proved_goals.add(goal)
             return True
        
        if goal in self.proved_goals:
             self.proof_chain.append(f"{indent}✓ {goal} was already proved")
             return True
        
        if depth >= max_depth:
             self.proof_chain.append(f"{indent}✗ Max depth reached for {goal}")
             return False
        
        applicable_rules = [rule for rule in self.kb.rules if rule.consequent == goal]

        if not applicable_rules:
            self.proof_chain.append(f"{indent}✗ No rules found to prove {goal}")
            return False
        
        for rule in applicable_rules: 
          self.proof_chain.append(
               f"{indent}→ Trying to prove {goal} using rule: "
               f"IF {' AND '.join(rule.antecedents)} THEN {goal}"
             )
          all_antecedents_proven = True
          for antecedent in rule.antecedents:
               if not self.prove_goal(antecedent, depth + 1, max_depth):
                    all_antecedents_proven= False
                    break 
                  
          if all_antecedents_proven:
               self.proof_chain.append(f"{indent}✓ {goal} is proven!")
               self.proved_goals.add(goal)
               self.kb.facts.add(goal)
               return True
        
        self.proof_chain.append(f"{indent}✗ Could not prove {goal}")
        return False  
                    
     def reset(self):
          self.proved_goals.clear()
          self.proof_chain.clear()