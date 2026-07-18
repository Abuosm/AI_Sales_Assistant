import streamlit as st
import plotly.express as px

from analytics import AnalyticsEngine
from database import execute_query

st.set_page_config(
    page_title="AI Sales Assistant",
    page_icon="🤖",
    layout="wide"
)

engine = AnalyticsEngine()

st.title("🤖 AI Sales Analytics Assistant")
st.markdown("## 📊 Business Overview")

# -----------------------
# KPI SECTION
# -----------------------

col1, col2, col3 = st.columns(3)

total_sales = execute_query("""
SELECT ROUND(SUM(SalesAmount),2) AS TotalSales
FROM sales
""")

total_orders = execute_query("""
SELECT COUNT(*) AS Orders
FROM sales
""")

promo = execute_query("""
SELECT COUNT(*) AS Promotions
FROM sales
WHERE Promotion='Yes'
""")

with col1:
    st.metric(
        "💰 Total Sales",
        f"₹{total_sales.iloc[0,0]:,.2f}"
    )

with col2:
    st.metric(
        "🛒 Orders",
        int(total_orders.iloc[0,0])
    )

with col3:
    st.metric(
        "🎯 Promotions",
        int(promo.iloc[0,0])
    )

st.divider()

# -----------------------
# QUESTION INPUT
# -----------------------

question = st.text_input(
    "Ask a business question",
    placeholder="Example: Which region had highest sales?"
)

# -----------------------
# ANALYSIS
# -----------------------

if st.button("Analyze"):

    if question.strip() == "":
        st.warning("Please enter a question.")
        st.stop()

    response = engine.process(question)

    if response:

        sql, result = response

        st.success("✅ Analysis Completed")

        st.subheader("Generated SQL")
        st.code(sql, language="sql")

        st.subheader("Analysis Result")
        st.dataframe(result, use_container_width=True)

        # -----------------------
        # BUSINESS INSIGHT
        # -----------------------

        st.subheader("🤖 Business Insight")

        if not result.empty:

            first = result.iloc[0]

            name = first.iloc[0]
            value = first.iloc[1]

            if isinstance(value, (int, float)):
                value = f"{value:,.2f}"

            st.success(f"""
### 📈 Key Insight

Top performer is **{name}**

**Performance Value:** {value}

This indicates that **{name}** is currently leading based on your query.

Management should continue investing in this segment while investigating lower-performing regions for improvement.
""")

        # -----------------------
        # CHART
        # -----------------------

        if len(result.columns) >= 2:

            fig = px.bar(
                result,
                x=result.columns[0],
                y=result.columns[1],
                text=result.columns[1],
                title="Business Analysis"
            )

            fig.update_layout(
                template="plotly_white",
                height=500
            )

            st.plotly_chart(
                fig,
                use_container_width=True
            )

    else:
        st.error("❌ I couldn't understand the question.")