class TermeDictionnaire:

    def __init__(self, terme: str, domaine: str, definition: str, equivalent_anglais: str):
        self.terme = terme
        self.domaine = domaine
        self.definition = definition
        self.equivalent_anglais = equivalent_anglais

    def __repr__(self):
        return f"[{self.terme}, {self.equivalent_anglais}]"
