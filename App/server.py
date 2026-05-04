from shinywidgets import render_widget, output_widget
from shiny import reactive, ui, render
from data import df
from plots import create_country_map, create_line_time, create_type_bar, create_target, create_sub_target, create_weapon, create_sub_weapon, create_extreme_map, create_line_land, create_success_pie, create_suicide_pie

def server(input, output, session):

# ------------------------------------------------------------ Calc -----------------------------------------------------------
    # Return df based on Year Slider (range)
    @reactive.calc
    def year_range_map():
        year = input.year()
        return df[(df['year'] >= year[0]) & (df['year'] <= year[1])]
    
    # Return df based on attack types select, and countries select
    @reactive.calc
    def country_atttype_df():
        countries = input.countries()
        attack_types = input.attack_types()
        filter = df.eventid.notna()
        if len(countries) > 0:
            filter = filter & df['country_txt'].isin(countries)
        if len(attack_types) > 0:
            filter = filter & df['attacktype1_txt'].isin(attack_types)

        return df[filter]
    
    # Return df based on Year Slider (range or compare), and countries select
    @reactive.calc
    def year_country_df():
        countries = input.countries_bar()
        years = input.year_bar()
        split_years = input.year_split_bar()
        if split_years:
            filter = (df['year'] == years[0]) | (df['year'] == years[1])
        else:
            filter = (df['year'] >= years[0]) & (df['year'] <= years[1])
        if len(countries) > 0:
            filter = filter & df['country_txt'].isin(countries)
        return df[filter]
    
    # Return df based on attack types select
    @reactive.calc
    def atttype_df():
        attack_type = input.attack_types_wt()
        return df[df['attacktype1_txt'] == attack_type]
    
    #Return df of top 10 targets (relies on `atttype_df()`)
    @reactive.calc
    def targets_df():
        attack_type = atttype_df()
        top_10_target = attack_type['targtype1_txt'].value_counts().head(10).index.tolist()
        return attack_type[df['targtype1_txt'].isin(top_10_target)]
    
    #Return df of top 5 weapons (relies on `atttype_df()`)
    @reactive.calc
    def weapons_df():
        attack_type = atttype_df()
        weapons = attack_type['weaptype1_txt'].value_counts().head(5).index.tolist()
        return attack_type[attack_type['weaptype1_txt'].isin(weapons)]
    
    #Return df based on selected metric and the amount of top values selected
    @reactive.calc
    def extreme_df():
        metric = input.metric()
        ntop = input.ntop()
        top_i = sorted(df[metric].value_counts().index)[-ntop:]
        return df[df[metric].isin(top_i)]
# ------------------------------------------------------------ Texts -----------------------------------------------------------
    @output
    @render.text
    def total_attacks():
        return len(df)
    
    @output
    @render.text
    def country_count():
        return len(df.country_txt.unique())
    
    @output
    @render.text
    def years_info():
        return f"{df.year.min()} - {df.year.max()}"

    @output
    @render.text
    def nkills():
        return df.nkill.sum()
# ------------------------------------------------------------ Plots -----------------------------------------------------------
    @output
    @render.plot
    def line_land():
        return create_line_land(df)
    
    @output
    @render.plot
    def suicide_pie():
        return create_suicide_pie(df)
    
    @output
    @render.plot
    def success_pie():
        return create_success_pie(df)

    @output
    @render_widget
    def line_time():
        filtered_df = country_atttype_df()
        country_split = input.country_split()
        type_split = input.type_split()
        return create_line_time(filtered_df, type_split, country_split)
    
    @output
    @render_widget
    def type_bar():
        df_bar = year_country_df()
        country_split = input.country_split_bar()
        year_split = input.year_split_bar()
        return create_type_bar(df_bar, country_split, year_split)


    @output
    @render_widget
    def sum_map():
        df_map = year_range_map()
        return create_country_map(df_map)
    
    @output
    @render_widget
    def weapon():
        attack_type = weapons_df()
        return create_weapon(attack_type)
    
    @output
    @render_widget
    def subweapon():
        attack_type = weapons_df()
        return create_sub_weapon(attack_type)
    
    @output
    @render_widget
    def target():
        attack_type = targets_df()
        return create_target(attack_type)
    
    @output
    @render_widget
    def subtarget():
        attack_type = targets_df()
        return create_sub_target(attack_type)
    
    @output
    @render_widget
    def extreme_map():
        df_ext = extreme_df()
        return create_extreme_map(df_ext, input.metric())
# ------------------------------------------------------------ Effects -----------------------------------------------------------

    #Flip the other switch off
    @reactive.effect
    @reactive.event(input.country_split_bar)
    def handle_country_switch():
        if input.country_split_bar():
            ui.update_switch("year_split_bar", value=False)

    #Flip the other switch off
    @reactive.effect
    @reactive.event(input.year_split_bar)
    def handle_country_switch():
        if input.year_split_bar():
            ui.update_switch("country_split_bar", value=False)