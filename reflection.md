# Assignment 2 Reflection

This assignment showed me how Python can turn a plain spreadsheet of numbers into something you can actually read and explore. Pandas handled the data, and Streamlit turned it into an interactive page without me having to write any HTML.

Pandas made the work much simpler because I could load the CSV in one line, add calculated columns like yards per game, and filter rows without writing long loops. The same steps would work on thousands of records, not just twelve.

I chose total passing yards, total touchdowns, yards per game, and TD to INT ratio because together they show both production and ball security. The bar chart makes it easy to rank players, while the scatter plot shows who scores a lot without throwing many interceptions.

The biggest insight was that the leader in yards is not automatically the most efficient. Avery Cole led with 290 yards per game, but had a TD to INT ratio of 2.44, below the group's 2.70. Logan Price had the fewest yards per game but the best ratio at 5.33. Jordan Reed was strong in both areas, with 24 touchdowns and a 3.43 ratio.

An organization could use a dashboard like this to compare performance, spot weak areas, and filter down to what matters. A business could do the same with sales by store or product instead of quarterback stats.

My main challenges were that the lesson data only had six records, so I added six more, and that filtering out every player left nothing to calculate. I fixed that with a warning message that stops the page before the charts load. Using total yards divided by total games also mattered, since players did not all play the same number of games.
