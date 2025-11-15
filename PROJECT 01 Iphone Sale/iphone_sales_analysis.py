
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go

data = pd.read_csv("apple_products.csv")

print(data.isnull().sum())  # check Data missing ya cleaning krne ke liye use krte hai

print(data.describe()) # ye function number wala colum/row/data ko access krta hai...statistical data 

# Objective- Find Top 10 Apple Iphone India sales..through rating

highest_rated = data.sort_values(by=["Star Rating"],ascending=False)
highest_rated = highest_rated.head(10)

print(highest_rated['Product Name'])


# Objective -> Lets have a look at the number of ratings of the highest rated i phone on flipkart..

iphones = highest_rated["Product Name"].value_counts()
print(iphones)
label = iphones.index
count = highest_rated["Number Of Ratings"]
figure = px.bar(highest_rated,x=label,y=count,title="Number of Rating of highest rated i phones")
figure.show()

# Objective-> y=sales price  x=rating by using bubble graph(scatter plot)

figure = px.scatter(data_frame=data,x="Number Of Ratings",y="Sale Price",size="Discount Percentage",trendline="ols",title="Relation between sale price and number of rating")
figure.show()





# ✅ Save as HTML
figure.write_html("iphone_sales_graph.html")
print("✅ Graph saved successfully!")

# ✅ Open manually in Chrome
import webbrowser
webbrowser.open("iphone_sales_graph.html")






