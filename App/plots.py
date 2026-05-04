import plotly.express as px
import matplotlib.pyplot as plt
from data import metric_select, type_color_map


#--------------------------------------------------- Overview  --------------------------------------------

def create_line_land(df):
    attacks_per_year = df.groupby("year").size()
    fig = plt.plot(attacks_per_year.index, attacks_per_year.values)
    plt.title("Attacks per Year")
    plt.xlabel("Year")
    plt.ylabel("Number of Attacks")
    plt.grid(True, alpha=0.3)
    return fig

def create_suicide_pie(df):
    success_counts = df['success'].value_counts()
    fig = plt.pie(success_counts, labels=['Failed', 'Successful'], autopct='%1.1f%%', startangle=90)
    plt.title('Attack Success Rate')
    return fig

def create_success_pie(df):
    suicide_counts = df['suicide'].value_counts()
    fig = plt.pie(suicide_counts, labels=['Non-Suicide', 'Suicide'], autopct='%1.1f%%', startangle=90)
    plt.title('Suicide Rate')
    return fig

#--------------------------------------------------- Number of Attacks --------------------------------------------

def create_line_time(df, type_split, country_split):
    # Compare Attack Type by Colour and Country by Line Style
    if type_split & country_split:
        df_agg = df.groupby(['year', 'country_txt', 'attacktype1_txt']).size().reset_index(name='count')
        fig = px.line(df_agg, x='year', y='count', color='attacktype1_txt', color_discrete_map=type_color_map, line_dash='country_txt')
        fig.update_layout(
            title="Terrorist Attacks Over Time by Attack Type and Country",
            xaxis_title="Year",
            yaxis_title="Number of Attacks",
            legend_title="Attack Type (Line Style = Country)",
        )
    # Compare Attack Type by Colour
    elif type_split:
        df_agg = df.groupby(['year', 'attacktype1_txt']).size().reset_index(name='count')
        fig = px.line(df_agg, x='year', y='count', color='attacktype1_txt', color_discrete_map=type_color_map)
        fig.update_layout(
            title="Terrorist Attacks Over Time by Attack Type",
            xaxis_title="Year",
            yaxis_title="Number of Attacks",
            legend_title="Attack Type",
        )
    # Compare Country by Colour
    elif country_split:
        df_agg = df.groupby(['year', 'country_txt']).size().reset_index(name='count')
        fig = px.line(df_agg, x='year', y='count', color='country_txt')
        fig.update_layout(
            title="Terrorist Attacks Over Time by Country",
            xaxis_title="Year",
            yaxis_title="Number of Attacks",
            legend_title="Country",
        )
    else:
        df_agg = df.groupby(['year']).size().reset_index(name='count')
        fig = px.line(df_agg, x='year', y='count')
        fig.update_layout(
            title="Global Terrorist Attacks Over Time (1970-2017)",
            xaxis_title="Year",
            yaxis_title="Total Number of Attacks",
        )


    fig.update_xaxes(range=[1970, 2017])
    fig.update_yaxes(range=[0, 17000])
    return fig


def create_type_bar(df, country_split, year_split):
    # Compare Years by Colour
    if year_split:
        df['year'] = df['year'].astype(str)
        df_agg = df.groupby(['attacktype1_txt', 'year']).size().reset_index(name='count')
        fig = px.bar(df_agg, x='count', y='attacktype1_txt', color='year', category_orders={'attacktype1_txt': df.groupby('attacktype1_txt').size().sort_values(ascending=False).index}, barmode='group')
        fig.update_layout(
            title="Attack Type Distribution by Year",
            xaxis_title="Number of Attacks",
            yaxis_title="Attack Type",
            legend_title="Year",
            yaxis=dict(categoryorder='total ascending')
        )
    # Compare Country by Colour
    elif country_split:
        df_agg = df.groupby(['attacktype1_txt', 'country_txt']).size().reset_index(name='count')
        fig = px.bar(df_agg, x='count', y='attacktype1_txt', color='country_txt', category_orders={'attacktype1_txt': df.groupby('attacktype1_txt').size().sort_values(ascending=False).index})
        fig.update_layout(
            title="Attack Type Distribution by Country",
            xaxis_title="Number of Attacks",
            yaxis_title="Attack Type",
            legend_title="Country",
            yaxis=dict(categoryorder='total ascending')
        )
    else:
        df_agg = df.groupby(['attacktype1_txt']).size().sort_values(ascending=False).reset_index(name='count')
        fig = px.bar(df_agg, x='count', y='attacktype1_txt')
        fig.update_layout(
            title="Total Attacks by Type",
            xaxis_title="Number of Attacks",
            yaxis_title="Attack Type",
            yaxis=dict(categoryorder='total ascending')
        )

    fig.update_xaxes(range=[0, 90000])
    return fig

#--------------------------------------------------- Targets and Weapons --------------------------------------------

def create_weapon(df):
    df_agg = df.groupby(['weaptype1_txt']).size().sort_values(ascending=False).reset_index(name='count')
    fig = px.bar(df_agg, y='weaptype1_txt', x='count')
    fig.update_layout(
        title="Top 5 Most Commonly Used Weapon Types",
        xaxis_title="Number of Attacks",
        yaxis_title="Weapon Type",
        yaxis=dict(categoryorder='total ascending')
    )
    return fig

def create_sub_weapon(df):
    df_agg = df.groupby(['weaptype1_txt', 'weapsubtype1_txt']).size().sort_values(ascending=False).reset_index(name='count')
    fig = px.bar(df_agg, y='weapsubtype1_txt', x='count', color='weaptype1_txt')
    fig.update_layout(
        title="Most Common Sub-Weapons by Weapon Type",
        xaxis_title="Number of Attacks",
        yaxis_title="Sub-Weapon Type",
        legend_title="Weapon Type",
        yaxis=dict(categoryorder='total ascending')
    )
    return fig

def create_target(df):
    df_agg = df.groupby(['targtype1_txt']).size().sort_values(ascending=False).reset_index(name='count')
    fig = px.bar(df_agg, y='targtype1_txt', x='count')
    fig.update_layout(
        title="Top 10 Primary Target Types for Terrorist Attacks",
        xaxis_title="Number of Attacks",
        yaxis_title="Target Type",
        yaxis=dict(categoryorder='total ascending'),
    )
    return fig

def create_sub_target(df):
    df_agg = df.groupby(['targtype1_txt', 'targsubtype1_txt']).size().reset_index(name='count')
    # Take top 6 sub types from each target type
    top_6_per_type = (
        df_agg.sort_values('count', ascending=False)
        .groupby('targtype1_txt')
        .head(6)
        .reset_index(drop=True)
    )
    fig = px.bar(top_6_per_type, y='targsubtype1_txt', x='count', color='targtype1_txt')
    fig.update_layout(
        title="Top 6 Sub-Targets by Main Target Type",
        xaxis_title="Number of Attacks",
        yaxis_title="Sub-Target Type",
        legend_title="Main Target Type",
        yaxis=dict(categoryorder='total ascending')
    )
    return fig

#---------------------------------------------------- Map ---------------------------------------------------
def create_country_map(df):
    df_agg = df.groupby(['country_txt']).size().reset_index(name='count')
    fig = px.choropleth(df_agg, locations='country_txt', locationmode='country names', color='count',color_continuous_scale='Reds', title="Global Distribution of Terrorist Attacks",
        labels={'count': 'Number of Attacks', 'country_txt': 'Country'})

    fig.update_layout(
        width=1800,
        height=800,
        title_x=0.5,
        title_font_size=16,
        coloraxis_colorbar=dict(
            title="Total Attacks",
            thickness=15,
            len=0.7
        ),
        geo=dict(
            showframe=False,
            showcoastlines=True,
            coastlinecolor="lightgray",
            projection_type='natural earth'
        )
    )
    return fig

#---------------------------------------------------- Extremes ---------------------------------------------------

def create_extreme_map(df, metric):
    df = df.fillna("Unknow")
    metric_label = metric_select.get(metric)

    # Set which columns to show in hover based on the metric selected
    if metric == 'nkill' or metric == 'nwound':
        hover_fields = {
            'nkill': True,
            'nwound': True,
            'attacktype1_txt': True,
            'targtype1_txt': True,
            'weaptype1_txt': True,
            'target1': True
        }
    elif metric == 'propvalue':
        hover_fields = {
            'propvalue': True,
            'attacktype1_txt': True,
            'targtype1_txt': True,
            'targsubtype1_txt': True,
            'weaptype1_txt': True
        }
    elif metric == 'ransomamt':
        hover_fields = {
            'ransomamt': True,
            'hostkidoutcome_txt': True,
            'attacktype1_txt': True,
            'targtype1_txt': True,
            'target1': True
        }

    fig = px.scatter_geo(
        df,
        lat='latitude',
        lon='longitude',
        hover_name='country_txt',
        hover_data={
            'country_txt': True,
            'city': True,
            'year': True,
            'gname': True,
            **hover_fields,
            'latitude': False,
            'longitude': False
        },
        size=metric,
        color=metric,
        color_continuous_scale='Viridis',
        title=f"Extreme Cases: Geographic Distribution of {metric_label}",
        labels={
            metric: metric_label,
            'country_txt': 'Country',
            'city': 'City',
            'year': 'Year',
            'nkill': 'Deaths',
            'nwound': 'Injuries',
            'propvalue': 'Property Damage',
            'ransomamt': 'Ransom Amount',
            'attacktype1_txt': 'Attack Type',
            'targtype1_txt': 'Target Type',
            'targsubtype1_txt': 'Target Subtype',
            'weaptype1_txt': 'Weapon Type',
            'target1': 'Specific Target',
            'hostkidoutcome_txt': 'Hostage Outcome',
            'gname': 'Activist Group Name',
            'motive': 'Motive',
            'summary': 'Summary'
        },
        size_max=30
    )

    fig.update_layout(
        width=1800,
        height=800,
        title_x=0.5,
        title_font_size=16,
        coloraxis_colorbar=dict(
            title=metric_label,
            thickness=15,
            len=0.7
        ),
        geo=dict(
            showframe=False,
            showcoastlines=True,
            coastlinecolor="lightgray",
            projection_type='natural earth'
        )
    )
    
    fig.update_traces(
        marker=dict(
            sizemin=3,
            line=dict(width=0.5, color='darkgray')
        ),
    )

    fig.update_layout(
        width=1800,
        height=800,
    )
    return fig