# Health advisory wrapper. Uses OpenAI GPT-3.5 if OPENAI_API_KEY is provided.
# Otherwise returns a templated advisory.
import os
import openai

OPENAI_KEY = os.environ.get('OPENAI_API_KEY')
if OPENAI_KEY:
    openai.api_key = OPENAI_KEY

def get_health_advisory(city, pm25):
    pm25 = float(pm25)
    if OPENAI_KEY:
        prompt = (f"The PM2.5 level in {city} is {pm25}. Provide a concise health advisory "
                  "for general public and vulnerable groups (children, elderly, pregnant women). "
                  "Keep it under 120 words.")
        try:
            resp = openai.ChatCompletion.create(
                model='gpt-3.5-turbo',
                messages=[{'role':'user','content':prompt}],
                max_tokens=150,
                temperature=0.2
            )
            return resp['choices'][0]['message']['content'].strip()
        except Exception as e:
            return f"(OpenAI error) Could not fetch advisory: {e}"
    # fallback templated advisory
    if pm25 <= 30:
        return "Air quality is good. No special precautions needed."
    elif pm25 <= 60:
        return "Air quality is satisfactory. Sensitive individuals should consider light activity."
    elif pm25 <= 90:
        return "Air quality is moderate. Children and elderly should reduce prolonged outdoor exertion."
    elif pm25 <= 120:
        return "Air quality is poor. Wear masks outdoors and avoid strenuous activity. Those with respiratory illness should stay indoors."
    else:
        return "Air quality is very poor. Stay indoors with windows closed. Use air purifiers if available and seek medical attention if symptoms worsen."
