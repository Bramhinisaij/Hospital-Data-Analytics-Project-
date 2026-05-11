import mysql.connector
import pandas as pd
import matplotlib.pyplot as plt
from openai import OpenAI
import os

# -----------------------------
# OPENAI API CONFIGURATION
# -----------------------------

client = OpenAI(
    api_key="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"
)

# -----------------------------
# MYSQL DATABASE CONNECTION
# -----------------------------

conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="Manjula@7806",
    database="hospital_db"
)

# -----------------------------
# LOAD DATA FROM MYSQL
# -----------------------------

query = "SELECT * FROM patients"

df = pd.read_sql(query, conn)

# -----------------------------
# DISPLAY BASIC INFORMATION
# -----------------------------

print("\nFIRST 5 RECORDS:\n")
print(df.head())

print("\nTOTAL PATIENTS:")
print(len(df))

print("\nCOLUMN NAMES:")
print(df.columns)

# -----------------------------
# GENDER DISTRIBUTION GRAPH
# -----------------------------

plt.figure(figsize=(6,5))

df['GENDER'].value_counts().plot(kind='bar')

plt.title("Gender Distribution")

plt.xlabel("Gender")

plt.ylabel("Count")

plt.tight_layout()

plt.savefig("gender_chart.png")

print("\nGender chart saved successfully!")

plt.show(block=True)

# -----------------------------
# AGE DISTRIBUTION GRAPH
# -----------------------------

plt.figure(figsize=(6,5))

# Convert birthdate column to datetime
df['BIRTHDATE'] = pd.to_datetime(df['BIRTHDATE'])

# Calculate age
current_year = pd.Timestamp.now().year

df['AGE'] = current_year - df['BIRTHDATE'].dt.year

# Plot histogram
df['AGE'].plot(kind='hist', bins=10)

plt.title("Patient Age Distribution")

plt.xlabel("Age")

plt.ylabel("Number of Patients")

plt.tight_layout()

plt.savefig("age_distribution.png")

print("\nAge distribution chart saved successfully!")

plt.show(block=True)

# -----------------------------
# EXPORT CLEANED DATA TO CSV
# -----------------------------

df.to_csv("hospital_cleaned_data.csv", index=False)

print("\nCleaned dataset exported successfully!")

# Show current save location
print("\nFiles saved in folder:")
print(os.getcwd())

# -----------------------------
# AI ANALYTICS SECTION
# -----------------------------

summary = df.describe(include='all').to_string()

response = client.chat.completions.create(
    model="gpt-4.1-mini",
    messages=[
        {
            "role": "user",
            "content": f"""
            Analyze this hospital dataset and provide:

            1. Patient insights
            2. Age trends
            3. Gender trends
            4. Business recommendations
            5. Risk observations

            Dataset Summary:
            {summary}
            """
        }
    ]
)

print("\nAI GENERATED INSIGHTS:\n")

print(response.choices[0].message.content)

# -----------------------------
# CLOSE DATABASE CONNECTION
# -----------------------------

conn.close()

print("\nPROJECT EXECUTED SUCCESSFULLY!")