class PlannerAgent:

    def analyze_question(self, question):

        question = question.lower()

        intent = {}

        # -----------------------------
        # SALES
        # -----------------------------
        if any(word in question for word in [
            "sales",
            "revenue",
            "performance",
            "income",
            "turnover"
        ]):
            intent["metric"] = "sales"

        # -----------------------------
        # INVENTORY
        # -----------------------------
        elif any(word in question for word in [
            "inventory",
            "stock",
            "quantity"
        ]):
            intent["metric"] = "inventory"

        # -----------------------------
        # PROMOTION
        # -----------------------------
        if any(word in question for word in [
            "promotion",
            "campaign",
            "offer",
            "discount"
        ]):
            intent["promotion"] = True

        # -----------------------------
        # REGION
        # -----------------------------
        regions = ["north", "south", "east", "west"]

        for region in regions:
            if region in question:
                intent["region"] = region.capitalize()

        # -----------------------------
        # CATEGORY
        # -----------------------------
        categories = [
            "tea",
            "coffee",
            "juices",
            "soft drinks",
            "energy drinks"
        ]

        for category in categories:
            if category in question:
                intent["category"] = category

        # -----------------------------
        # OPERATIONS
        # -----------------------------
        if any(word in question for word in [
            "highest",
            "top",
            "best",
            "maximum"
        ]):
            intent["operation"] = "highest"

        elif any(word in question for word in [
            "lowest",
            "minimum",
            "least"
        ]):
            intent["operation"] = "lowest"

        elif any(word in question for word in [
            "average",
            "avg",
            "mean"
        ]):
            intent["operation"] = "average"

        return intent