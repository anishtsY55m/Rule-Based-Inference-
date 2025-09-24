class RuleBasedInference:
    def __init__(self):
        self.facts = set()
        self.rules = []

    def add_rule(self, antecedent, consequent):
        
        self.rules.append((antecedent, consequent))

    def add_fact(self, fact):
        self.facts.add(fact)

    def forward_chain(self):
        new_fact_found = True
        while new_fact_found:
            new_fact_found = False
            for ante, cons in self.rules:

                
                if isinstance(ante, list):
                    
                    if "OR" in ante:
                        conditions = [c for c in ante if c != "OR"]
                        condition_met = any(cond in self.facts for cond in conditions)

                   
                    elif "NOT" in ante:
                        conditions = [c for c in ante if c != "NOT"]
                        condition_met = all(c in self.facts for c in conditions[:-1]) and conditions[-1] not in self.facts

                    else:
                        condition_met = all(condition in self.facts for condition in ante)

                
                else:
                    condition_met = ante in self.facts

     
                if condition_met and cons not in self.facts:
                    self.facts.add(cons)
                    new_fact_found = True
                    print(f"Inferred new fact: {cons}")

        print("\nInference complete. Final facts:")
        for fact in sorted(self.facts):
            print(f"- {fact}")


if __name__ == "__main__":
    
    print("=== Q1: Cheetah Example ===")
    system = RuleBasedInference()


    system.add_rule("has_fur", "is_mammal")
    system.add_rule("has_feathers", "is_bird")
    system.add_rule(["is_mammal", "eats_meat"], "is_carnivore")
    system.add_rule(["is_mammal", "has_hooves"], "is_ungulate")
    system.add_rule(["is_carnivore", "has_tawny_color", "has_dark_spots"], "is_cheetah")
    system.add_rule(["is_carnivore", "has_tawny_color", "has_black_stripes"], "is_tiger")

  
    system.add_fact("has_fur")
    system.add_fact("eats_meat")
    system.add_fact("has_tawny_color")
    system.add_fact("has_dark_spots")

    system.forward_chain()


    print("\n=== Q2: Tiger Example ===")
    system = RuleBasedInference()

   
    system.add_rule("has_fur", "is_mammal")
    system.add_rule("has_feathers", "is_bird")
    system.add_rule(["is_mammal", "eats_meat"], "is_carnivore")
    system.add_rule(["is_mammal", "has_hooves"], "is_ungulate")
    system.add_rule(["is_carnivore", "has_tawny_color", "has_dark_spots"], "is_cheetah")
    system.add_rule(["is_carnivore", "has_tawny_color", "has_black_stripes"], "is_tiger")

   
    system.add_fact("has_fur")
    system.add_fact("eats_meat")
    system.add_fact("has_tawny_color")
    system.add_fact("has_black_stripes")

    system.forward_chain()


    print("\n=== Q3: OR and NOT Example ===")
    system = RuleBasedInference()

 
    system.add_rule(["has_wings", "OR", "can_fly"], "is_bird")

    system.add_rule(["has_fur", "NOT", "lays_eggs"], "is_mammal")


    system.add_fact("has_wings")  
    system.add_fact("has_fur")    


    system.forward_chain()
