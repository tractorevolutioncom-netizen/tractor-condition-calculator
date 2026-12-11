import streamlit as st

st.set_page_config(page_title='Used Tractor Condition & Value Calculator', page_icon='🚜', layout='wide')
st.title('Used Tractor Condition & Value Calculator')
st.write('Explore how estimated repair costs and condition-related discounts affect a comparable used tractor price.')
a,b=st.columns(2)
with a:
    base=st.number_input('Comparable tractor price (USD)', min_value=0, value=85000, step=1000)
    discount=st.slider('Additional condition discount (%)', 0, 50, 10)
with b:
    repairs=st.number_input('Estimated immediate repair costs (USD)', min_value=0, value=5000, step=500)
    transport=st.number_input('Transport and other acquisition costs (USD)', min_value=0, value=1000, step=100)
value=max(0,base*(1-discount/100)-repairs)
x,y,z=st.columns(3)
x.metric('Illustrative adjusted value',f'${value:,.0f}')
y.metric('Condition discount',f'${base*discount/100:,.0f}')
z.metric('Indicative total acquisition cost',f'${value+repairs+transport:,.0f}')
st.bar_chart({'USD':{'Comparable price':base,'Adjusted value':value,'Acquisition cost':value+repairs+transport}})
st.caption('Scenario model only. Discounts are user-defined assumptions, not verified market statistics. Avoid counting the same defect in both the discount and repair costs.')
st.header('How tractor condition affects resale value')
st.write('Inspect engine performance, transmission operation, hydraulic systems, tires, electrical systems and maintenance records before purchasing used agricultural machinery. Obtain repair estimates and compare machines of similar age, power, configuration and operating hours. Local demand and dealer support can also affect transaction prices.')
st.markdown('For a broader estimate that considers tractor specifications and other valuation factors, use the [used tractor price calculator](https://tractorevolution.com/used-tractor-price-calculator/).')
