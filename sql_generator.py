class SQLGenerator:

    def generate(self, intent):

        metric = intent.get("metric")
        promotion = intent.get("promotion")
        region = intent.get("region")
        operation = intent.get("operation")

        # -----------------------------
        # HIGHEST SALES
        # -----------------------------
        if metric == "sales" and operation == "highest":

            sql = """
            SELECT Region,
                   SUM(SalesAmount) AS TotalSales
            FROM sales
            """

            conditions = []

            if promotion:
                conditions.append("Promotion='Yes'")

            if region:
                conditions.append(f"Region='{region}'")

            if conditions:
                sql += " WHERE " + " AND ".join(conditions)

            sql += """
            GROUP BY Region
            ORDER BY TotalSales DESC
            """

            return sql

        # -----------------------------
        # REGION-WISE SALES
        # -----------------------------
        if metric == "sales":

            sql = """
            SELECT Region,
                   SUM(SalesAmount) AS TotalSales
            FROM sales
            """

            conditions = []

            if promotion:
                conditions.append("Promotion='Yes'")

            if region:
                conditions.append(f"Region='{region}'")

            if conditions:
                sql += " WHERE " + " AND ".join(conditions)

            sql += """
            GROUP BY Region
            ORDER BY TotalSales DESC
            """

            return sql

        # -----------------------------
        # PROMOTION PERFORMANCE
        # -----------------------------
        if promotion:

            return """
            SELECT Promotion,
                   SUM(SalesAmount) AS TotalSales,
                   AVG(InventoryAfter) AS AvgInventory
            FROM sales
            GROUP BY Promotion
            ORDER BY TotalSales DESC
            """

        # -----------------------------
        # INVENTORY
        # -----------------------------
        if metric == "inventory":

            return """
            SELECT Category,
                   AVG(InventoryAfter) AS AvgInventory
            FROM sales
            GROUP BY Category
            ORDER BY AvgInventory ASC
            """

        return None