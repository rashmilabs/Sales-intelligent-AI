import pandas as pd
import streamlit as st
import numpy as np
from sklearn.linear_model import LinearRegression
from sklearn.metrics import r2_score
import google.generativeai as genai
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

     elif page=="⚠️ Risk Alerts":
       st.subheader("⚠️ RISK ALERTS")
       st.divider()

       df['Date']=pd.to_datetime(df['Date'])
       df['Month']=df['Date'].dt.to_period('M').astype(str)

       months= sorted(df['Month'].unique())
       last_month=months[-1]
       previous_month=months[-2]

       monthly_productrev=df.groupby(['Month','Product'])['Revenue'].sum()
       st.subheader("Risk Alerts")
      
       alerts_found=False

       for pro in df['Product'].unique():
         last=monthly_productrev[last_month][pro]
         pre=monthly_productrev[previous_month][pro]
         changes=((last-pre)/pre)*100
       try:
          if changes<=20:
            st.error=(f"🔴 {pro} revenue dropped {changes:.1f}% vs last month!")
            alert_found = True
          elif changes<=10:
            st.warning(f"🟡 {pro} revenue declined {changes:.1f}% vs last month")
            alert_found = True
       except:
          pass
       if not alerts_found:
         st.success("✅ No major risk alerts! Business is stable.")
     elif page == "📦 Inventory":
        st.title("📦 Inventory Recommendations")
        st.divider()

        product_revenue = df.groupby('Product')['Revenue'].sum()
        product_units = df.groupby('Product')['Units_Sold'].sum()
        avg_units = product_units.mean()

        st.subheader("📦 Stock Recommendations")

        for product in product_units.index:
          units = product_units[product]
          if units >= avg_units * 1.5:
            st.success(f"📈 {product} — High demand! Increase stock levels.")
          elif units <= avg_units * 0.5:
            st.error(f"📉 {product} — Low demand! Consider reducing stock.")
          else:
            st.info(f"✅ {product} — Stable demand. Maintain current stock.")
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