import streamlit as st

# App Title
st.title("🥤 Customize Your Smoothie! 🥤")
st.write("Choose the fruits you want in your custom Smoothie!")

# Customer Name Input
name_on_order = st.text_input('Name on Smoothie:')
st.write('The name on your Smoothie will be:', name_on_order)

# SniS (Streamlit outside Snowflake) mein connection aise banta hai:
cnx = st.connection("snowflake")
session = cnx.session()

# Load fruit options from Snowflake table
fruit_df = session.table("SMOOTHIES.PUBLIC.FRUIT_OPTIONS").to_pandas()

# Multiselect widget
ingredients_list = st.multiselect(
    'Choose up to 5 ingredients:',
    fruit_df['FRUIT_NAME'],
    max_selections=5
)

if ingredients_list:
    ingredients_string = ''
    for fruit_chosen in ingredients_list:
        ingredients_string += fruit_chosen + ' '
        
    # SQL Insert Statement
    my_insert_stmt = """insert into smoothies.public.orders(ingredients, name_on_order)
                values ('""" + ingredients_string + """', '""" + name_on_order + """')"""
    
    time_to_insert = st.button('Submit Order')
    
    if time_to_insert:
        session.sql(my_insert_stmt).collect()
        st.success('Your Smoothie is ordered! 🎉', icon="✅")