import pandas as pd

df = pd.read_csv("data_clean.csv")

country_coords = df.groupby('country_txt').agg({
    'latitude': 'median',
    'longitude': 'median'
}).reset_index()

attack_types = list(df.attacktype1_txt.unique())
countries = list(df.country_txt.unique())

metric_select = {
    "nkill" : "Number of Deaths",
    "nwound" : "Number of Injuries",
    "propvalue" : "Property Damage in $",
    "ransomamt" : "Ransom Amount in $"
}

type_color_map = {
                'Bombing/Explosion': '#e41a1c',
                'Armed Assault': '#377eb8',
                'Assassination': '#4daf4a',
                'Hijacking': '#984ea3',
                'Hostage Taking (Kidnapping)': '#ff7f00',
                'Facility/Infrastructure Attack': '#ffff33',
                'Unarmed Assault': '#a65628',
                'Unknown': '#f781bf'
}