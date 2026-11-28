# ShopImpact

Conscious Shopping Dashboard by **Aaryan Odedra**  
IBCP Year 1 · CRS Artificial Intelligence  
Python Programming Summative Assessment · Scenario 1

ShopImpact shows how everyday shopping choices can affect a monthly carbon estimate. It lets students, young adults, and families compare new, second-hand, repaired, and refurbished items, then see how each logged purchase changes monthly spending and estimated impact.

## How to use the dashboard

1. Pick a product type, enter the price in rupees and the brand or shop, and check the live estimate.
2. Log the purchase. The dashboard updates spending, estimated impact, purchase count, and the breakdown for the selected month.
3. Compare the alternatives and illustrated tip for the selected category. The dashboard recognizes lower-impact purchases with Turtle drawings and monthly badges.
4. Choose **Load sample purchases** to explore the dashboard with 12 fictional examples across two months.

![ShopImpact with sample purchases, monthly totals, and illustrated Turtle badges](docs/screenshots/shopimpact-dashboard.png)

![Mobile purchase form showing an estimate of 0.60 kg CO₂e for second-hand clothing priced at ₹400](docs/screenshots/shopimpact-mobile.png)

The screenshots show the Streamlit interface rendered from test sessions with fictional purchases.

## Run locally

Use Python 3.11 or 3.12 and run these commands from the folder containing `app.py`.

```bash
python -m venv .venv
```

On Windows PowerShell, use the virtual environment's Python directly.

```powershell
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m streamlit run app.py
```

On macOS or Linux, use the following commands.

```bash
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python -m streamlit run app.py
```

Open the local URL printed by Streamlit. Run `python turtle_badge.py leaf` or `python turtle_badge.py sprout` to open either drawing in a desktop Turtle window with Tk support.

## How the app works

- `app.py` keeps a list of purchase dictionaries in Streamlit session state. Each purchase stores the date, product type, price, brand, and impact estimate. The selected month controls which purchases count toward dashboard totals and badges. A browser refresh or a new session can clear the list.
- The calculation is `price in ₹ × category factor in kg CO₂e per ₹`. Purchases use India Standard Time. Category factors are illustrative classroom values. Product materials, manufacturing, shipping, and verified brand data would be needed for a real footprint estimate. A higher price raises this app's estimate within the same category.
- **Eco Saver** requires at least three purchases and a monthly estimate of 15 kg CO₂e or less. **Low Impact Shopper** requires at least three purchases from lower-impact categories in the selected month. The app suggests actions and includes a fictional seller example for each product category. The brand field records the user's entry.
- `turtle_badge.py` supplies the leaf and sprout drawings for the dashboard. Its browser-compatible graphics work on servers without a desktop display.
- The `assets/` folder holds the stylesheet, header image, and Baskervville typeface. The app loads these files locally.
- [Design plan and wireframes](docs/design-plan.md) · [Test evidence](docs/testing.md)

## Artwork

The header image was made with the built-in ImageGen tool. [Header image](assets/market-still-life.webp)

<details>
<summary>Image generation prompt</summary>

Wide editorial photograph for the lead image in a conscious shopping field journal. A well-used natural linen market tote loosely folded on a sunlit warm limestone tabletop, on top of a folded moss-green cotton garment with one beautiful visible hand-stitched repair, a long olive branch sweeps diagonally into composition casting dappled shadows. Tactile threads, quiet late afternoon light, rich dark olive and honey-toned greens, warm off-white, restrained film grain. Intimate overhead three-quarter close-up, balanced subject grouping in middle-right, fills frame, natural relaxed styling, landscape 3:2 crop. No lettering, no people, no logo, no border, no interface or overlay.

</details>

Baskervville is bundled with its SIL Open Font License. [Font license](assets/fonts/OFL.txt)

## Deployment

Streamlit Community Cloud requires users to be 18 or older. Ask your teacher to arrange deployment through an eligible school account or specify an approved alternative. [Streamlit Terms of Use](https://streamlit.io/terms-of-use)

1. Create a GitHub repository and upload the contents of this folder to its `main` branch. Keep `app.py`, `turtle_badge.py`, `requirements.txt`, and `README.md` at the repository root. Upload the `assets/`, `docs/`, and `.streamlit/` folders with their contents and paths intact.
2. The person deploying the app needs admin access to the GitHub repository. From the school's Streamlit Community Cloud workspace, select **Create app**, choose the repository and `main` branch, and enter `app.py` as the file path. Use Python 3.12. [Streamlit deployment guide](https://docs.streamlit.io/deploy/streamlit-community-cloud/deploy-your-app/deploy)
3. Open the deployed app, log a test purchase, and verify the dashboard and Turtle drawings. Add the live URL below and to the submission PDF. Keep the submission PDF in your assessment submission so its candidate and school details stay private.

**Live app URL** · Pending deployment.
