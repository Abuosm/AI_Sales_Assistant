from analytics import AnalyticsEngine

engine = AnalyticsEngine()

question = input("Ask a business question: ")

response = engine.process(question)

if response:

    sql, result = response

    print("\nGenerated SQL\n")
    print(sql)

    print("\nResult\n")

    print(result)

else:

    print("Couldn't understand your question.")