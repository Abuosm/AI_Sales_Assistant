from planner_agent import PlannerAgent

planner = PlannerAgent()

question = input("Ask Question: ")

print(planner.analyze_question(question))