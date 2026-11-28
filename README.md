# ShopImpact

**Live Streamlit app** · PASTE_STREAMLIT_URL_HERE

**Aaryan Odedra** · IBCP Year 1 · CRS Artificial Intelligence  
Python Programming Summative Assessment · Scenario 1

ShopImpact is a conscious shopping dashboard. It estimates the carbon impact of purchases, shows how those estimates add up over a month, and suggests options such as buying second-hand, repairing an item, or choosing refurbished electronics.

![ShopImpact dashboard showing monthly spending, estimated emissions, and the two Turtle drawings](shopimpact-dashboard.png)

## What the app does

- **Live estimate.** Choose a product type and enter a price in rupees to see an estimate before logging a purchase. Add the brand or shop name to identify the entry in your purchase log.
- **Monthly breakdown.** Filter by month to see total spending, estimated CO₂e, purchase count, and a chart of estimated impact by product type.
- **Shopping alternatives.** See suggestions for the selected category and a practical shopping tip.
- **Badges and Turtle drawings.** A second-hand, repaired, or refurbished purchase unlocks the leaf. Three qualifying purchases in the selected month earn **Low Impact Shopper** and unlock the sprout. **Eco Saver** requires at least three purchases and a monthly estimate of 15 kg CO₂e or less.
- **Sample purchases.** Load 12 fictional purchases across two months to explore the dashboard and compare the results.

## How the estimates work

ShopImpact multiplies each item's price by its category factor. For example, second-hand clothing has a factor of **0.0015 kg CO₂e per ₹**, so a ₹400 purchase is estimated at **0.60 kg CO₂e**. The **How estimates work** panel lists the factors for all six categories.

The factors are illustrative values for the assessment. The model uses price and category as a proxy for emissions. Brand names identify entries in the log.

## How the app is built

`app.py` uses Python and Streamlit to calculate estimates, display the dashboard, and store purchase records as dictionaries in a list. Purchases are dated in India Standard Time. The log lives in the current Streamlit session, so starting a new session clears it.

`turtle_badge.py` uses the same drawing commands to create the leaf and sprout in desktop Turtle and in the browser. The header uses an ImageGen illustration and the Baskervville typeface. [Font license](Baskervville-OFL.txt)

## Project evidence

- [Design plan and wireframes](design-plan.md)
- [Test evidence](testing.md)
- [Mobile screenshot](shopimpact-mobile.png)
