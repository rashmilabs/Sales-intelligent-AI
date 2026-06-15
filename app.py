import pandas as pd
import streamlit as st
import numpy as np
from sklearn.linear_model import LinearRegression
from sklearn.metrics import r2_score
from dotenv import load_dotenv
import os
st.markdown("""
    <style>
    /* Dark theme */
    .stApp {
        background-color: #0e1117;
    }
    
    /* Sidebar styling */
    [data-testid="stSidebar"] {
        background-color: #161822;
        border-right: 1px solid #2d3250;
    }
    
    /* Metric cards */
    [data-testid="stMetric"] {
        background-color: #1e2130;
        border: 1px solid #2d3250;
        border-radius: 10px;
        padding: 15px;
    }
    
    /* Section cards */
    .section-card {
        background-color: #161822;
        border: 1px solid #2d3250;
        border-radius: 15px;
        padding: 25px;
        margin-bottom: 20px;
    }
    </style>
""", unsafe_allow_html=True)

st.set_page_config(
    page_title="SALES INTELLIGENCE AI",
    page_icon="🚀",
    layout="wide",
    initial_sidebar_state="expanded"
)

st.title("🚀SALES INTELLIGENCE AI")
st.write("""AI- Powered sales forecasting and business intelligence platdorm.
         upload your sales data to analyze performance , visualize trends,
         predict future sales, and generate actionable insights.""")
st.subheader("🗂️ Upload Your Dataset")

uploaded_file = st.file_uploader("Choose a CSV file containing sales data", type=["csv"])
with st.sidebar:
     st.sidebar.title("Navigation")
     
     if uploaded_file is not None:
        page = st.radio("Go to", [
            "📊 KPI Dashboard",
            "📈 Sales Forecasting",
            "🤖 AI Insights",
            "⚠️ Risk Alerts",
            "📦 Inventory",
            "💬 Q&A"
        ])

if uploaded_file is not None:
    df = pd.read_csv(uploaded_file)
    st.success("✅ File successfully uploaded!")
    st.divider()

    required_column=["Date",
            "Product",
            "Category",
            "Region",
            "Units_Sold",
            "Price_Per_Unit",
            "Revenue",]

    missing=[col for col in required_column
         if col not in df.columns]

    if missing:
     st.warning("⚠️ Some columns are missing please set those columns")
     column_mapping={}
     for col in missing:
        selected=st.selectbox(
           f"which column is your'{col}'?",
           options=df.columns.tolist(),
           key=col
        )
        column_mapping[selected]=col
     if st.button("✅ Applying the mapping"):
         df=df.rename(columns=column_mapping)
         st.success("✅ column mapping successfull, Please go to KPI Dashboard")
         # Sample template download
         sample_data = pd.DataFrame({
         'Date': ['2024-01-01', '2024-01-02'],
         'Product': ['Laptop', 'Mobile Phone'],
         'Category': ['Electronics', 'Electronics'],
         'Region': ['North', 'South'],
         'Units_Sold': [5, 3],
         'Price_Per_Unit': [45000, 15000],
         'Revenue': [225000, 45000]
         })

         csv_template = sample_data.to_csv(index=False)

         st.download_button(
         label="📥 Download Sample Template",
         data=csv_template,
         file_name="sample_sales_template.csv",
         mime="text/csv"
         )
    else:
        if page == "📊 KPI Dashboard":
          st.title("📊 KPI Dashboard")
          st.divider()
          st.subheader("📝DATA OVERVIEW")
          col1,col2,col3=st.columns(3)
          col1.metric("Total Records",len(df))
          col2.metric("Total product",df['Product'].nunique())
          col3.metric("Total Regions",df['Region'].nunique())
       
          df['Date'] = pd.to_datetime(df['Date'])

          total_revenue=df['Revenue'].sum()
          total_unitsold=df['Units_Sold'].sum()
          best_sellingproduct=df.groupby('Product')['Revenue'].sum().idxmax()
          lowest_sellingproduct=df.groupby('Product')['Revenue'].sum().idxmin()
          best_region=df.groupby('Region')['Revenue'].sum().idxmax()
          st.divider()

       
          st.subheader("📈KEY PERFORMANCE INDICATOR")
          col1, col2, col3 = st.columns(3)
          col1.metric("💰 Total Revenue", f"₹{total_revenue:,}")
          col2.metric("📦 Total Units Sold", f"{total_unitsold:,}")
          col3.metric("🏆 Best Product", best_sellingproduct)


          col4, col5 = st.columns(2)
          col4.metric("👎 Lowest Product", lowest_sellingproduct)
          col5.metric("🌍 Best Region", best_region)

          st.divider()
          st.subheader("📈MONTHLY REVENUE TREND")
          df['Month']=df['Date'].dt.to_period('M').astype(str)

          monthly_revenue=df.groupby('Month')['Revenue'].sum()
          st.line_chart(monthly_revenue)

          st.divider()
          st.subheader("📈 REVENUE BY CATEGORY TREND")
          category_revenue=df.groupby('Category')['Revenue'].sum()
          st.bar_chart(category_revenue)

          st.divider()
          st.subheader("🏆TOP 5 BEST PRODUCTS")
          best_topproduct=df.groupby('Product')['Revenue'].sum().sort_values(ascending=False).head(5)
          st.bar_chart(best_topproduct)

          st.divider()
          st.subheader("🌏REVENUE BY REGION")
          region_product=df.groupby('Region')['Revenue'].sum()
          st.bar_chart(region_product)
          st.divider()
          st.subheader("📊 Power BI Integration")

          col1, col2 = st.columns(2)


          with col1:
             st.markdown("**Step 1 — Export Your Data**")
             export_df = df.copy()
             export_df['Month'] = pd.to_datetime(export_df['Date']).dt.to_period('M').astype(str)
             export_df['Year'] = pd.to_datetime(export_df['Date']).dt.year
             export_df['Quarter'] = pd.to_datetime(export_df['Date']).dt.quarter.apply(lambda x: f"Q{x}")
             export_df['Day_of_Week'] = pd.to_datetime(export_df['Date']).dt.day_name()

             csv_export = export_df.to_csv(index=False)

             st.download_button(
             label="📥 Export Data for Power BI",
              data=csv_export,
             file_name="powerbi_ready_data.csv",
             mime="text/csv"
             )
             st.caption("Downloads your client data in Power BI ready format")


             with col2:
                 st.markdown("**Step 2 — Download Dashboard Template**")
                 try:
                  with open("sales_power_aii.pbit", "rb") as f:
                   pbit_data = f.read()

                  st.download_button(
                  label="📊 Download Power BI Template",
                  data=pbit_data,
                  file_name="sales_power_aii.pbit",
                  mime="application/octet-stream"
                  )
                  st.caption("Opens with all charts ready — just connect your data")

                 except:
                  st.warning("⚠️ Template file not found in project folder.")

                 st.info("""
                   💡 How to use:
                    1. Click Export Data → Downloads your client CSV
                    2. Click Download Template → Opens Power BI with all charts ready
                    3. In Power BI → Transform Data → Data Source Settings → Change to your downloaded CSV
                    4. All charts update with client data automatically!
                    """)
        elif page =="📈 Sales Forecasting":
         st.title("📈 SALES FORECASTING")
         st.divider()
         df['Date']=pd.to_datetime(df['Date'])
         df['Month']=df['Date'].dt.to_period('M').astype(str)
         monthly_revenues=df.groupby('Month')['Revenue'].sum().reset_index()
         monthly_revenues['monthly_numbers']=range(1,len(monthly_revenues)+1)

         x=monthly_revenues[['monthly_numbers']]
         y=monthly_revenues['Revenue']
        
         model=LinearRegression()
         model.fit(x,y)

         last_month= monthly_revenues['monthly_numbers'].max()
         future_month=np.array(range(last_month+1,last_month+7)).reshape(-1,1)
         future_revenue=model.predict(future_month)

         st.subheader("🔮Next 6 Month prediction")
         future_df=pd.DataFrame({
           'Month':[f"Future month{i}" for i in range(1,7)],
           'Predicted value':future_revenue.astype(int)
         })
         st.dataframe(future_df)
         st.bar_chart(future_df.set_index('Month'))

         st.subheader("📊 Actual vs Forecasted Revenue")

         # Actual data
         actual_chart = monthly_revenues[['Month', 'Revenue']].copy()
         actual_chart.columns = ['Month', 'Actual Revenue']
         actual_chart = actual_chart.set_index('Month')

         # Future data
         future_chart = pd.DataFrame({
         'Month': [f"Future {i}" for i in range(1, 7)],
         'Forecasted Revenue': future_revenue.astype(int)
         })
         future_chart = future_chart.set_index('Month')


         st.line_chart(actual_chart)
         st.line_chart(future_chart)

         y_predicted = model.predict(x)
         confidence = r2_score(y, y_predicted)


         st.subheader("🎯 Forecast Confidence")

         if confidence >= 0.9:
          st.success(f"✅ Excellent Confidence — {confidence:.0%}")
         elif confidence >= 0.7:
          st.warning(f"🟡 Good Confidence — {confidence:.0%}")
         elif confidence >= 0.5:
          st.warning(f"🟠 Moderate Confidence — {confidence:.0%}")
         else:
          st.error(f"🔴 Low Confidence — {confidence:.0%}")
         st.info("💡 Low confidence means sales follow seasonal patterns. A seasonal forecasting model would improve accuracy.")
    
        elif page == "🤖 AI Insights":
         st.title("🤖 AI Insights")
         st.divider()

         from groq import Groq
         load_dotenv()
         client = Groq(api_key=os.getenv("GROQ_API_KEY"))

         df['Date'] = pd.to_datetime(df['Date'])
         df['Month'] = df['Date'].dt.to_period('M').astype(str)

         # Build full data summary
         total_revenue = df['Revenue'].sum()
         total_units = df['Units_Sold'].sum()
         best_product = df.groupby('Product')['Revenue'].sum().idxmax()
         worst_product = df.groupby('Product')['Revenue'].sum().idxmin()
         best_region = df.groupby('Region')['Revenue'].sum().idxmax()
         worst_region = df.groupby('Region')['Revenue'].sum().idxmin()
         best_month = df.groupby('Month')['Revenue'].sum().idxmax()
         worst_month = df.groupby('Month')['Revenue'].sum().idxmin()
         best_category = df.groupby('Category')['Revenue'].sum().idxmax()
         top_products = df.groupby('Product')['Revenue'].sum().sort_values(ascending=False).head(5).to_dict()
         monthly_trend = df.groupby('Month')['Revenue'].sum().to_dict()
         region_revenue = df.groupby('Region')['Revenue'].sum().to_dict()

         data_summary = f"""
         You are a senior business analyst. Analyze this sales data and give actionable insights:
         - Total Revenue: {total_revenue:,}
         - Total Units Sold: {total_units:,}
         - Best Product: {best_product}
         - Worst Product: {worst_product}
         - Best Region: {best_region}
         - Worst Region: {worst_region}
         - Best Month: {best_month}
         - Worst Month: {worst_month}
         - Best Category: {best_category}
         - Top 5 Products: {top_products}
         - Monthly Trend: {monthly_trend}
         - Revenue by Region: {region_revenue}
         """

         # Generate button
         if st.button("🤖 Generate AI Insights"):
           with st.spinner("🧠 Analyzing your business data..."):

            # Insight 1 - Overall Performance
            r1 = client.chat.completions.create(
                model="llama-3.1-8b-instant",
                messages=[
                    {"role": "system", "content": data_summary},
                    {"role": "user", "content": "Give 2 lines about overall business performance. Be specific with numbers."}
                ]
            )
            st.subheader("📊 Overall Performance")
            st.info(r1.choices[0].message.content)

            # Insight 2 - Product Strategy
            r2 = client.chat.completions.create(
                model="llama-3.1-8b-instant",
                messages=[
                    {"role": "system", "content": data_summary},
                    {"role": "user", "content": "Give product strategy recommendations in 2-3 lines. Which to focus on, which to drop."}
                ]
            )
            st.subheader("📦 Product Strategy")
            st.info(r2.choices[0].message.content)

            # Insight 3 - Regional Strategy
            r3 = client.chat.completions.create(
                model="llama-3.1-8b-instant",
                messages=[
                    {"role": "system", "content": data_summary},
                    {"role": "user", "content": "Give regional expansion strategy in 2-3 lines. Where to expand, where to improve."}
                ]
            )
            st.subheader("🌍 Regional Strategy")
            st.info(r3.choices[0].message.content)

            # Insight 4 - Risk Warning
            r4 = client.chat.completions.create(
                model="llama-3.1-8b-instant",
                messages=[
                    {"role": "system", "content": data_summary},
                    {"role": "user", "content": "What are 2 business risks based on this data? Be specific."}
                ]
            )
            st.subheader("⚠️ Risk Warnings")
            st.warning(r4.choices[0].message.content)

            # Insight 5 - Action Plan
            r5 = client.chat.completions.create(
                model="llama-3.1-8b-instant",
                messages=[
                    {"role": "system", "content": data_summary},
                    {"role": "user", "content": "Give top 3 action items to increase revenue next month. Keep it practical."}
                ]
            )
            st.subheader("🚀 Action Plan for Next Month")
            st.success(r5.choices[0].message.content)

        elif page == "⚠️ Risk Alerts":
         st.title("⚠️ Risk Alerts")
         st.divider()

         from groq import Groq
         from dotenv import load_dotenv
         import os
         load_dotenv()
         client = Groq(api_key=os.getenv("GROQ_API_KEY"))

         df['Date'] = pd.to_datetime(df['Date'])
         df['Month'] = df['Date'].dt.to_period('M').astype(str)

         months = sorted(df['Month'].unique())

         if len(months) < 2:
             st.warning("Need at least 2 months of data for risk analysis.")
         else:
            last_month = months[-1]
            previous_month = months[-2]

            monthly_product_rev = df.groupby(['Month', 'Product'])['Revenue'].sum()

            if st.button("🔍 Analyze Risks with AI"):
               with st.spinner("🤖 Analyzing risks..."):

                risk_data = []
                for product in df['Product'].unique():
                    try:
                        last = monthly_product_rev[last_month][product]
                        prev = monthly_product_rev[previous_month][product]
                        change = ((last - prev) / prev) * 100
                        risk_data.append({
                            "product": product,
                            "last_month_revenue": int(last),
                            "previous_month_revenue": int(prev),
                            "change_percent": round(change, 1)
                        })
                    except:
                        pass

                total_revenue = df['Revenue'].sum()
                best_product = df.groupby('Product')['Revenue'].sum().idxmax()

                risk_summary = f"""
                You are a business risk analyst. Analyze these product revenue changes and identify risks:
                
                Products performance from {previous_month} to {last_month}:
                {risk_data}
                
                Total company revenue: {total_revenue}
                Best performing product overall: {best_product}
                
                For each product that has declined:
                - Explain the risk in simple business language
                - Give 1 specific recommendation
                - Rate the risk as HIGH, MEDIUM, or LOW
                
                For products that are growing, give a brief positive note.
                Keep each product analysis under 3 lines.
                """

                response = client.chat.completions.create(
                    model="llama-3.1-8b-instant",
                    messages=[
                        {"role": "system", "content": risk_summary},
                        {"role": "user", "content": "Give me a risk analysis for each product with recommendations."}
                    ]
                )

                ai_analysis = response.choices[0].message.content

                # Show individual product changes
                st.subheader("📊 Revenue Changes This Month")
                for item in risk_data:
                    change = item['change_percent']
                    product = item['product']
                    if change <= -20:
                        st.error(f"🔴 **{product}** — Revenue dropped {abs(change):.1f}% — HIGH RISK")
                    elif change <= -10:
                        st.warning(f"🟡 **{product}** — Revenue declined {abs(change):.1f}% — MEDIUM RISK")
                    elif change <= 0:
                        st.warning(f"🟠 **{product}** — Revenue slightly down {abs(change):.1f}%")
                    else:
                        st.success(f"✅ **{product}** — Revenue grew {change:.1f}%")

                st.divider()
                st.subheader("🤖 AI Risk Analysis and Recommendations")
                st.info(ai_analysis)
        elif page == "📦 Inventory":
         st.title("📦 Inventory Recommendations")
         st.divider()

         from groq import Groq
         from dotenv import load_dotenv
         import os
         load_dotenv()
         client = Groq(api_key=os.getenv("GROQ_API_KEY"))

         product_units = df.groupby('Product')['Units_Sold'].sum()
         product_revenue = df.groupby('Product')['Revenue'].sum()
         avg_units = product_units.mean()
         avg_revenue = product_revenue.mean()

         if st.button("📦 Generate AI Inventory Recommendations"):
            with st.spinner("🤖 Analyzing inventory..."):

             inventory_data = []
             for product in product_units.index:
                units = product_units[product]
                revenue = product_revenue[product]
                units_vs_avg = ((units - avg_units) / avg_units) * 100
                inventory_data.append({
                    "product": product,
                    "total_units_sold": int(units),
                    "total_revenue": int(revenue),
                    "performance_vs_average": f"{round(units_vs_avg, 1)}%"
                })

            inventory_summary = f"""
            You are a supply chain and inventory analyst. Analyze this product sales data:
            
            {inventory_data}
            
            Average units sold per product: {int(avg_units)}
            Average revenue per product: {int(avg_revenue)}
            
            For each product give:
            - Current stock status: Overstocked, Understocked, or Optimal
            - Specific recommendation with a percentage increase or decrease suggestion
            - Confidence level: High, Medium, or Low
            - One business reason for your recommendation
            
            Keep each product analysis under 3 lines.
            Be specific with numbers.
            """

            response = client.chat.completions.create(
                model="llama-3.1-8b-instant",
                messages=[
                    {"role": "system", "content": inventory_summary},
                    {"role": "user", "content": "Give me specific inventory recommendations for each product."}
                ]
            )

            ai_inventory = response.choices[0].message.content

            # Show visual status first
            st.subheader("📊 Current Stock Status")
            for product in product_units.index:
                units = product_units[product]
                if units >= avg_units * 1.5:
                    st.success(f"📈 **{product}** — {int(units):,} units sold — High Demand")
                elif units <= avg_units * 0.5:
                    st.error(f"📉 **{product}** — {int(units):,} units sold — Low Demand")
                else:
                    st.info(f"✅ **{product}** — {int(units):,} units sold — Stable")

            st.divider()
            st.subheader("🤖 AI Inventory Recommendations")
            st.info(ai_inventory)
        elif page == "💬 Q&A":
         st.title("💬 Ask Your Data")
         st.divider()

         from groq import Groq

         load_dotenv()
         client = Groq(api_key=os.getenv("GROQ_API_KEY"))

         df['Date'] = pd.to_datetime(df['Date'])
         df['Month'] = df['Date'].dt.to_period('M').astype(str)

         # Build data summary for AI context
         total_revenue = df['Revenue'].sum()
         best_product = df.groupby('Product')['Revenue'].sum().idxmax()
         worst_product = df.groupby('Product')['Revenue'].sum().idxmin()
         best_region = df.groupby('Region')['Revenue'].sum().idxmax()
         best_month = df.groupby('Month')['Revenue'].sum().idxmax()
         top_products = df.groupby('Product')['Revenue'].sum().sort_values(ascending=False).head(5).to_dict()
         monthly_trend = df.groupby('Month')['Revenue'].sum().to_dict()

         data_summary = f"""
         You are a sales data analyst assistant. Answer questions based only on this data:
         - Total Revenue: {total_revenue:,}
         - Best Product: {best_product}
         - Worst Product: {worst_product}
         - Best Region: {best_region}
         - Best Month: {best_month}
         - Top 5 Products Revenue: {top_products}
         - Monthly Revenue Trend: {monthly_trend}
         Give short, clear, business-friendly answers. Keep it under 5 lines.
         """

         st.info("💡 Ask anything — 'Which month had highest sales?', 'Why is revenue dropping?', 'What should we focus on?'")

         question = st.text_input("💬 Ask anything about your sales data:")

         if question:
           with st.spinner("🤖 Thinking..."):
            response = client.chat.completions.create(
                model="llama-3.1-8b-instant",
                messages=[
                    {"role": "system", "content": data_summary},
                    {"role": "user", "content": question}
                ]
            )
            answer = response.choices[0].message.content
            st.success(answer)
else:
    st.info("👆 Please upload a CSV file to get started.")            
