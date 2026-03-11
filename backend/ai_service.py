import os
from dotenv import load_dotenv
from groq import Groq

load_dotenv()

api_key = os.getenv("GROQ_API_KEY")

if api_key:
    client = Groq(api_key=api_key)
else:
    client = None


def generate_ai_summary(insights):

    if client is None:
        return f"""
Executive Summary:

Total revenue reached {insights['total_revenue']} with strong performance
in the {insights['top_category']} category.

The {insights['top_region']} region generated the highest sales contribution.
Overall units sold exceeded {insights['total_units_sold']} indicating strong
market demand.
"""

    prompt = f"""
You are a senior business analyst preparing a report for executive leadership.

Sales Insights:
Total Revenue: {insights['total_revenue']}
Total Units Sold: {insights['total_units_sold']}
Top Product Category: {insights['top_category']}
Top Region: {insights['top_region']}
Cancelled Orders: {insights['cancelled_orders']}

Write a concise executive-level sales summary explaining the business performance.
"""

    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[
            {"role": "system", "content": "You are a professional business analyst."},
            {"role": "user", "content": prompt}
        ]
    )

    return response.choices[0].message.content