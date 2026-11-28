"""ShopImpact conscious shopping dashboard for Aaryan Odedra."""

import math
from base64 import b64encode
from datetime import datetime, timedelta, timezone
from decimal import Decimal, ROUND_HALF_UP
from html import escape
from pathlib import Path

import streamlit as st

from turtle_badge import leaf_svg, sprout_svg


PRODUCT_TYPES = {
    "New clothing": {
        "factor": 0.006,
        "lower_impact": False,
        "example_seller": "Campus Swap",
        "alternatives": ("Check a local thrift shop for a similar item.",
                         "Borrow or swap an outfit for a one-off event."),
    },
    "Second-hand clothing": {
        "factor": 0.0015,
        "lower_impact": True,
        "example_seller": "Reuse Market",
        "alternatives": ("Try a local clothing swap to avoid delivery.",
                         "Mend a garment you already own."),
    },
    "New shoes": {
        "factor": 0.009,
        "lower_impact": False,
        "example_seller": "Neighbourhood Cobbler",
        "alternatives": ("Ask a local cobbler whether your current pair can be repaired.",
                         "Look for a gently used pair that fits well."),
    },
    "Repaired shoes": {
        "factor": 0.002,
        "lower_impact": True,
        "example_seller": "Shoe Repair Stand",
        "alternatives": ("Replace worn insoles or laces where practical.",
                         "Ask a cobbler whether a resole can extend the shoe's life."),
    },
    "New electronics": {
        "factor": 0.012,
        "lower_impact": False,
        "example_seller": "Device Workshop",
        "alternatives": ("Compare refurbished options with a clear warranty.",
                         "Check whether a battery or part replacement will do."),
    },
    "Refurbished electronics": {
        "factor": 0.004,
        "lower_impact": True,
        "example_seller": "Device Workshop",
        "alternatives": ("Look for a nearby refurbisher with a repair warranty.",
                         "Borrow or rent a device for a short-term need."),
    },
}

ECO_SAVER_LIMIT = 15
BADGE_MIN_PURCHASES = 3
INDIA_TIME = timezone(timedelta(hours=5, minutes=30))
SHOPPING_TIPS = (
    "Check what you already own before trying a new product.",
    "Compare repair costs before replacing something you use often.",
    "Give yourself a day to decide on a non-essential purchase.",
)


def estimate_impact(product_type, price):
    """Estimate kg CO₂e using the category's illustrative factor per rupee."""
    return price * PRODUCT_TYPES[product_type]["factor"]


def format_impact(impact):
    rounded = Decimal(str(impact)).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)
    return f"{rounded:,.2f}"


def make_purchase(product_type, price, brand, purchased_on):
    brand = brand.strip()
    if not brand:
        raise ValueError("Enter a brand or seller to log the purchase.")
    if price is None or not math.isfinite(price) or price <= 0:
        raise ValueError("Enter a price greater than ₹0.")

    return {
        "product_type": product_type,
        "price": price,
        "brand": brand,
        "date": purchased_on,
        "impact": estimate_impact(product_type, price),
    }


def purchases_for_month(purchases, month):
    month_start = month.replace(day=1)
    return [purchase for purchase in purchases
            if purchase["date"].replace(day=1) == month_start]


def summarize_purchases(purchases):
    return {
        "count": len(purchases),
        "spend": math.fsum(purchase["price"] for purchase in purchases),
        "impact": math.fsum(purchase["impact"] for purchase in purchases),
        "lower_impact_count": sum(
            PRODUCT_TYPES[purchase["product_type"]]["lower_impact"] for purchase in purchases
        ),
    }


def earned_badges(purchases):
    summary = summarize_purchases(purchases)
    badges = []
    if summary["count"] >= BADGE_MIN_PURCHASES and summary["impact"] <= ECO_SAVER_LIMIT:
        badges.append("Eco Saver")
    if summary["lower_impact_count"] >= BADGE_MIN_PURCHASES:
        badges.append("Low Impact Shopper")
    return badges


def demo_purchases(reference_date):
    """Make twelve fictional purchases across the current and previous month."""
    previous_month = reference_date.replace(day=1) - timedelta(days=1)
    examples = (
        ("New clothing", 520, "Town Market", 1),
        ("Second-hand clothing", 260, "Campus Swap", 2),
        ("Repaired shoes", 320, "Neighbourhood Cobbler", 3),
        ("Refurbished electronics", 680, "Device Workshop", 4),
        ("New shoes", 520, "City Footwear", 5),
        ("Second-hand clothing", 190, "Campus Swap", 6),
        ("Repaired shoes", 240, "Neighbourhood Cobbler", 7),
        ("Refurbished electronics", 360, "Device Workshop", 8),
        ("Second-hand clothing", 160, "Reuse Market", 9),
        ("Repaired shoes", 210, "Shoe Repair Stand", 10),
    )
    purchases = [
        make_purchase(product_type, price, brand, reference_date.replace(day=min(day, reference_date.day)))
        for product_type, price, brand, day in examples
    ]
    purchases.append(make_purchase("New electronics", 3200, "Electronics Counter", previous_month))
    purchases.append(make_purchase("New clothing", 1250, "Town Market", previous_month.replace(day=12)))
    return purchases


ASSETS = Path(__file__).resolve().parent / "assets"


def data_uri(mime, data):
    return f"data:{mime};base64,{b64encode(data).decode('ascii')}"


@st.cache_data(show_spinner=False)
def header_assets():
    styles = (ASSETS / "shopimpact.css").read_text(encoding="utf-8")
    for style in ("regular", "italic"):
        font = (ASSETS / "fonts" / f"baskervville-{style}.woff2").read_bytes()
        styles = styles.replace(f"FONT_{style.upper()}", data_uri("font/woff2", font))
    photo = data_uri("image/webp", (ASSETS / "market-still-life.webp").read_bytes())
    return styles, photo


def botanical_image(drawing, alt=""):
    uri = data_uri("image/svg+xml", drawing.encode("utf-8"))
    return f'<img src="{uri}" alt="{escape(alt, quote=True)}">'


def render_header():
    styles, photo = header_assets()
    st.html(f"""<style>{styles}</style>
        <div class="journal-top">
            <div class="wordmark"><i class="brand-leaf" aria-hidden="true"></i>ShopImpact</div>
            <nav aria-label="Page sections"><a href="#log-a-purchase" target="_self">Log a purchase</a>
            <a href="#monthly-dashboard" target="_self">Monthly impact</a>
            <a href="#monthly-badges" target="_self">Badges</a></nav>
        </div>
        <header class="journal-hero">
            <div class="hero-copy"><h1>Your shopping<br><em>footprint</em></h1>
            <p>Explore the impact of what you buy and find ways to tread a little lighter.</p>
            <div class="byline">
                <div><strong>By Aaryan Odedra</strong>
                <span>IBCP Year 1 · CRS Artificial Intelligence</span>
                <span>Python Programming Summative Assessment</span></div>
            </div></div>
            <img class="hero-photo" src="{photo}" alt="A repaired green garment, a linen market bag and an olive branch in afternoon light.">
        </header>""")


def render_purchase_entry(today):
    inputs, suggestions = st.columns([1.5, 1], gap="medium")
    with inputs, st.container(border=True, key="entry_card"):
        st.subheader("Log a purchase", anchor="log-a-purchase")
        product_type = st.selectbox("Product type", PRODUCT_TYPES, key="product_type")
        price_col, brand_col = st.columns(2)
        with price_col:
            price = st.number_input("Price (₹)", min_value=0.0, value=None, step=1.0,
                                    format="%.2f", placeholder="Enter price", key="price")
        with brand_col:
            brand = st.text_input("Brand", max_chars=60, placeholder="Enter a brand or seller", key="brand")

        preview = "—" if price is None else f"{format_impact(estimate_impact(product_type, price))} kg CO₂e"
        with st.container(key="estimate_strip"):
            preview_col, button_col = st.columns([3, 2], vertical_alignment="center")
            with preview_col:
                st.metric("Live impact estimate", preview)
            with button_col:
                logged = st.button("Log purchase", type="primary", key="log_purchase", width="stretch")
        st.caption("Estimates use illustrative carbon factors for each product type.")
        if logged:
            try:
                purchase = make_purchase(product_type, price, brand, today)
            except ValueError as error:
                st.error(str(error))
            else:
                st.session_state.purchases.append(purchase)
                st.session_state.month = today.replace(day=1)
                st.success("Purchase added to this month's dashboard.")

    with suggestions, st.container(border=True, key="alternatives_card"):
        category = PRODUCT_TYPES[product_type]
        motif = sprout_svg() if category["lower_impact"] else leaf_svg()
        st.html(f'<div class="advice-heading"><h2>Greener alternatives</h2>'
                f'<div class="advice-art" aria-hidden="true">{botanical_image(motif)}</div></div>')
        st.write(f"Ideas for **{product_type.lower()}**")
        for alternative in category["alternatives"]:
            st.markdown(f"- {alternative}")
        st.caption(f"Fictional seller example · {category['example_seller']}")
        tip = SHOPPING_TIPS[len(st.session_state.purchases) % len(SHOPPING_TIPS)]
        with st.container(key="journal_tip"):
            st.caption(f"Shopping tip · {tip}")


def render_badges(purchases):
    badges = earned_badges(purchases)
    summary = summarize_purchases(purchases)

    st.subheader("Monthly badges", anchor="monthly-badges")
    if summary["lower_impact_count"]:
        drawings = botanical_image(leaf_svg(), "Turtle leaf badge")
        if "Low Impact Shopper" in badges:
            drawings += botanical_image(sprout_svg(), "Turtle sprout badge")
        st.html(f'<figure class="specimens">{drawings}</figure>')
        if "Low Impact Shopper" in badges:
            st.caption("You unlocked the Turtle leaf and sprout this month.")
        else:
            st.caption("Turtle leaf unlocked for choosing repair, resale, or refurbishment.")
    st.markdown("**Eco Saver**")
    st.caption("Log at least 3 purchases and keep the month's estimated impact at or below 15 kg CO₂e.")
    if "Eco Saver" in badges:
        st.success("Eco Saver earned")

    st.markdown("**Low Impact Shopper**")
    st.caption("Log at least 3 second-hand, repaired, or refurbished purchases in the month.")
    if "Low Impact Shopper" in badges:
        st.success("Low Impact Shopper earned")
    else:
        st.progress(summary["lower_impact_count"] / BADGE_MIN_PURCHASES,
                    text=f"{summary['lower_impact_count']} of {BADGE_MIN_PURCHASES} qualifying purchases")

def render_table(headers, rows):
    """Render a readable table and escape user-entered cell values."""
    header_cells = "".join(f'<th scope="col">{escape(header)}</th>' for header in headers)
    table_rows = []
    for row in rows:
        cells = "".join(f"<td>{escape(str(cell))}</td>" for cell in row)
        table_rows.append(f"<tr>{cells}</tr>")
    st.html(f'<div class="table-scroll" tabindex="0">'
            f'<table class="shopimpact-table"><thead><tr>{header_cells}</tr></thead>'
            f'<tbody>{"".join(table_rows)}</tbody></table></div>')


def render_impact_chart(purchases):
    impact_by_type = {}
    for purchase in purchases:
        product_type = purchase["product_type"]
        impact_by_type[product_type] = impact_by_type.get(product_type, 0) + purchase["impact"]

    max_impact = max(impact_by_type.values()) or 1
    bars = []
    for product_type, impact in sorted(impact_by_type.items(), key=lambda item: item[1], reverse=True):
        width = 100 * (impact / max_impact)
        bars.append(f'<li><span>{escape(product_type)}</span>'
                    f'<span class="track" aria-hidden="true"><span class="bar" style="width:{width:.2f}%"></span></span>'
                    f'<strong>{format_impact(impact)}</strong></li>')
    st.markdown("**Estimated impact by product type (kg CO₂e)**")
    st.html(f'<ul class="impact-chart" aria-label="Estimated kg CO₂e by product type">{"".join(bars)}</ul>')


def render_dashboard(today):
    dashboard, badge_card = st.columns([1.5, 1], gap="medium")
    with dashboard, st.container(border=True, key="month_card"):
        heading, controls = st.columns([3, 2], vertical_alignment="center")
        with heading:
            st.subheader("Monthly dashboard", anchor="monthly-dashboard")
        with controls:
            if st.button("Load sample purchases", key="load_sample", width="stretch",
                         disabled=st.session_state.sample_loaded):
                st.session_state.purchases.extend(demo_purchases(today))
                st.session_state.sample_loaded = True
                st.session_state.month = today.replace(day=1)
                st.rerun()

        all_purchases = st.session_state.purchases
        months = {today.replace(day=1)}
        months.update(purchase["date"].replace(day=1) for purchase in all_purchases)
        month = st.selectbox("Month", sorted(months, reverse=True),
                             format_func=lambda value: value.strftime("%B %Y"), key="month")
        purchases = purchases_for_month(all_purchases, month)
        summary = summarize_purchases(purchases)
        with st.container(key="monthly_totals"):
            spend, impact, count = st.columns([1.15, 1.45, 0.8])
            spend.metric("Total spend", f"₹{summary['spend']:,.2f}")
            impact.metric("Est. impact", f"{format_impact(summary['impact'])} kg CO₂e")
            count.metric("Purchases", summary["count"])

        if st.session_state.sample_loaded:
            st.caption("Sample purchases are included in the current and previous months.")
        if purchases:
            render_impact_chart(purchases)
            with st.expander("View purchase log"):
                render_table(("Date", "Product type", "Brand", "Price (₹)", "Est. kg CO₂e"), [
                    (purchase["date"], purchase["product_type"], purchase["brand"],
                     f"{purchase['price']:,.2f}", format_impact(purchase["impact"]))
                    for purchase in sorted(purchases, key=lambda item: item["date"], reverse=True)
                ])
        else:
            st.info("Log a purchase or load samples to see this month's impact chart.")

    with badge_card, st.container(border=True, key="badges_card"):
        render_badges(purchases)


def main():
    st.set_page_config(page_title="ShopImpact | Conscious Shopping", page_icon="🌿", layout="wide")
    st.session_state.setdefault("purchases", [])
    st.session_state.setdefault("sample_loaded", False)
    today = datetime.now(INDIA_TIME).date()

    render_header()
    render_purchase_entry(today)
    render_dashboard(today)
    with st.expander("How estimates work"):
        st.write("Estimated kg CO₂e = price in Indian rupees × the product type's coefficient. "
                 "These illustrative coefficients are for classroom comparison. Purchases are dated in India Standard Time "
                 "and stay in this browser session. Displayed figures are rounded to two decimals.")
        render_table(("Product type", "Illustrative kg CO₂e per ₹"), [
            (product_type, f"{details['factor']:.4f}")
            for product_type, details in PRODUCT_TYPES.items()
        ])


if __name__ == "__main__":
    main()
