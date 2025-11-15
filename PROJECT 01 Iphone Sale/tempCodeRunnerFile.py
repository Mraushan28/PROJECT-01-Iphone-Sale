figure = px.scatter(data_frame=data,x="Number Of Ratings",y="Sale Price",size="Discount Percentage",trendline="ols",title="Relation between sale price and number of rating")
figure.show()
