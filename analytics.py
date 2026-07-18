from planner_agent import PlannerAgent
from sql_generator import SQLGenerator
from database import execute_query


class AnalyticsEngine:

    def __init__(self):

        self.planner = PlannerAgent()
        self.generator = SQLGenerator()

    def process(self, question):

        intent = self.planner.analyze_question(question)

        sql = self.generator.generate(intent)

        if sql is None:
            return None

        result = execute_query(sql)

        return sql, result