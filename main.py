

import requests
import pandas as pd
import os
import time
from dotenv import load_dotenv

load_dotenv()
apikey = os.getenv("API_KEY")

if not apikey:
    raise ValueError("API key not found in .env file")

df = pd.DataFrame()

for i in range(1, 501):

    success = False

    for attempt in range(5):
        try:
            r = requests.get(
                f"https://api.themoviedb.org/3/movie/popular?api_key={apikey}&language=en-US&page={i}",
                timeout=30
            )

            r.raise_for_status()
            data = r.json()

            success = True
            break

        except requests.exceptions.RequestException as e:
            print(f"Retry {attempt + 1} for page {i}: {e}")
            time.sleep(5 * (attempt + 1))

    if not success:
        print(f"Could not fetch page {i}. Stopping.")
        break

    temp_df = pd.DataFrame(data['results'])[
        ['id', 'title', 'release_date', 'overview',
         'vote_average', 'vote_count']
    ]

    df = pd.concat([df, temp_df], ignore_index=True)

    print(f"Page {i} completed | Total movies: {len(df)}")

    # Save progress after every successful page
    df.to_csv('movies.csv', index=False)

    time.sleep(2)

print("Data saved successfully!")
print("Total movies collected:", len(df))
