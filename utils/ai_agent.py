import json
import requests
import os
#load environment variables from a .env file if it exists
from dotenv import load_dotenv
import streamlit as st

import pandas as pd
import numpy as np

# months = ["Jan","Feb","Mar","Apr","Mei","Jun","Jul","Agu","Sep","Okt","Nov","Des"]

# np.random.seed(42)  # untuk hasil random yang konsisten

# # Data sederhana
# revenue = np.array([120, 140, 160, 155, 180, 210, 230, 220, 205, 240, 260, 300])
# cost    = np.array([80,  95,  110, 115, 120, 140, 155, 150, 145, 165, 175, 200])
# profit  = revenue - cost

# df = pd.DataFrame({"Bulan": months,
#                    "Pendapatan": revenue,
#                    "Biaya": cost,
#                    "Laba": profit
#                 })

load_dotenv()
OPENROUTER_API_KEY = os.getenv("OPENROUTER_API_KEY")

OPENROUTER_API_KEY = st.secrets["OPENROUTER_API_KEY "] 

default_system_promp ="""Sebagai analis data yang berpengalaman, Anda akan menerima DataFrame dalam bentuk string JSON. 
Tugas Anda adalah menganalisis data ini dan memberikan ringkasan singkat serta wawasan atau saran yang paling relevan. 
Fokus pada anomali, tren yang signifikan, atau area yang berpotensi untuk dioptimalkan.

Pastikan setiap poin dalam insights dan recommendations singkat dan langsung ke intinya. Maksimum 5 poin untuk setiap kategori maksimal 20 kata. Jangan berikan penjelasan tambahan di luar format JSON.
hilangkan \n, jangan keluar dari format yang akan di berikan.
Berikan respons Anda dalam format JSON dengan struktur berikut:
{
  "insights": [
    "Wawasan 1",
    "Wawasan 2",
    "..."
  ],
  "recommendations": [
    "Saran 1",
    "Saran 2",
    "..."
  ]
}

"""
def call_ai_agent(prompt, system_message=None, dataframe=None):
    try :
        assert OPENROUTER_API_KEY is not None, "OPENROUTER_API_KEY is not set in environment variables"
        response = requests.post(
                url="https://openrouter.ai/api/v1/chat/completions",
                headers={
                    "Authorization": f"Bearer {OPENROUTER_API_KEY}",
                    "Content-Type": "application/json",
                    "HTTP-Referer": "<YOUR_SITE_URL>", # Optional. Site URL for rankings on openrouter.ai.
                    "X-Title": "<YOUR_SITE_NAME>", # Optional. Site title for rankings on openrouter.ai.
                    },
                data=json.dumps({
                    "model": "openai/gpt-oss-20b",
                    "messages": [
                        {
                            "role": "user",
                            "content": f"{dataframe.to_string() if dataframe is not None else ''}\n\n{prompt}"
                        },
                        {
                            "role": "system",
                            "content": system_message or default_system_promp
                        }
                    ]
                })
            )
    except AssertionError as e:
        print(e)
        return None
    response = response.json()
    message = response['choices'][0]['message']['content']
    #check for errors
    if "error" in response:
        print(f"Error: {response['error']}")
        return None
    return message

# response = call_ai_agent("Buatkan ringkasan insight dari data diatas", dataframe=df)
