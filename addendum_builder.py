class AddendumBuilder:
    def __init__(self):
        self.sections = []

    def add_policy(self, text):
        self.sections.append(f"[POLICY]\n{text}")

    def add_context(self, text):
        self.sections.append(f"[CONTEXT]\n{text}")

    def add_constraints(self, text):
        self.sections.append(f"[CONSTRAINTS]\n{text}")

    def build(self):
        return "\n\n".join(self.sections)