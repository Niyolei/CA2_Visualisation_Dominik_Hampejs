from shiny import ui
from shinywidgets import output_widget
from data import countries, attack_types, metric_select

def app_ui(request):
    return ui.page_fluid(
        ui.page_navbar(
            ui.nav_panel("Overview",
                ui.h3("Global Terrorism Database (GTD)"),
                ui.div("Database create from collecting terrorist attack that apear in media around the world. The original dataset contains very detailed information about each attack and this is an attemp to sumarise and explore them."),
                ui.hr(),
                ui.row(
                    ui.column(2,
                        ui.card(
                            ui.h5("Total Attacks"),
                            ui.output_text("total_attacks"),
                        ),                          
                        ui.card(
                            ui.h5("Countries Affected"),
                            ui.output_text("country_count")
                        ),
                        ui.card(
                            ui.h5("Time Period"),
                            ui.output_text("years_info")
                        ),
                        ui.card(
                            ui.h5("Total Deaths"),
                            ui.output_text("nkills")
                        ),
                    ),
                    ui.column(10,
                        ui.row(
                            ui.output_plot("line_land")
                        ),
                        ui.row(
                            ui.column(6, ui.output_plot("success_pie")),
                            ui.column(6, ui.output_plot("suicide_pie"))
                        )       
                    )
                )
            ),
            ui.nav_panel("Attacks over Time",
                ui.navset_pill(
                    ui.nav_panel("Line Chart",
                        ui.layout_sidebar(
                            ui.sidebar(
                                ui.input_selectize("attack_types", "Attack Type Filter", choices=attack_types, selected="None", multiple=True),
                                ui.input_selectize("countries", "Country Filter", choices=countries, selected="None", multiple=True),
                                ui.input_switch("type_split", "Compare Attack Types", value=False),
                                ui.input_switch("country_split", "Compare Countries", value=False),
                            ),
                            ui.card(
                                output_widget("line_time"),
                                height="800px"
                            )                 
                        )
                    ),
                    ui.nav_panel("Bar Chart",
                        ui.layout_sidebar(
                            ui.sidebar(
                                ui.input_slider("year_bar", "Select Years", min=1970, max=2017, value=[1970, 2017], step=1),
                                ui.input_selectize("countries_bar", "Country Filter", choices=countries, selected="None", multiple=True),
                                ui.input_switch("year_split_bar", "Compare Years", value=False),
                                ui.input_switch("country_split_bar", "Compare Countries", value=False),
                            ),
                            ui.card(
                                output_widget("type_bar"),
                                height="800px"
                            )    
                        )
                    ),
                    ui.nav_panel("Map",
                        ui.layout_sidebar(
                            ui.sidebar(
                                ui.input_slider("year", "Select Year", min=1970, max=2017, value=[1970, 2017], step=1),
                            ),
                            output_widget("sum_map"),
                        )
                    ),
                )
            ),
            ui.nav_panel("Targets and Weapons",
                ui.layout_sidebar(
                    ui.sidebar(
                        ui.input_selectize("attack_types_wt", "Attack Type Filter", choices=attack_types, selected="Bombing/Explosion"),
                    ),
                    ui.layout_column_wrap(
                        ui.card(output_widget("weapon")),
                        ui.card(output_widget("subweapon")),
                        ui.card(output_widget("target")),
                        ui.card(output_widget("subtarget")),
                        width=1/2,
                        heights_equal="row"
                    )
                )
            ),
            ui.nav_panel("Exreme Cases",
                ui.layout_sidebar(
                    ui.sidebar(
                        ui.input_selectize("metric", "Select Extreme Metric", choices=metric_select),
                        ui.input_slider("ntop", "Select the Top Amount", min=1, max=15, step=1, value=5)
                    ),
                    output_widget("extreme_map"),
                )
            ),
            title="Terrorism Around the World"
        )
    )