import streamlit as st
import pandas as pd
import numpy as np
import plotly.graph_objects as go

# ─── Page Config ─────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="Ashby Material Selector",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ─── Custom CSS ───────────────────────────────────────────────────────────────
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Playfair+Display:wght@400;600&family=Source+Sans+3:wght@300;400;500&display=swap');

html, body, [class*="css"] {
    font-family: 'Source Sans 3', sans-serif;
}
h1, h2, h3 {
    font-family: 'Playfair Display', serif !important;
}
.main-title {
    font-family: 'Playfair Display', serif;
    font-size: 2rem;
    font-weight: 600;
    color: #1a1a1a;
    letter-spacing: -0.02em;
    margin-bottom: 0.1rem;
}
.subtitle {
    font-size: 0.82rem;
    color: #888;
    letter-spacing: 0.06em;
    text-transform: uppercase;
    margin-bottom: 1.5rem;
}
.stat-card {
    background: #ffffff;
    border: 0.5px solid #e4e4e0;
    border-radius: 6px;
    padding: 12px 16px;
}
.stat-label {
    font-size: 0.68rem;
    color: #aaa;
    text-transform: uppercase;
    letter-spacing: 0.06em;
    margin-bottom: 4px;
}
.stat-value {
    font-size: 0.92rem;
    font-weight: 600;
    color: #1a1a1a;
    font-family: 'Playfair Display', serif;
    line-height: 1.3;
}
.section-label {
    font-size: 0.68rem;
    color: #999;
    text-transform: uppercase;
    letter-spacing: 0.07em;
    margin-bottom: 6px;
    font-weight: 500;
}
div[data-testid="stSidebar"] {
    background-color: #f4f3f0;
    border-right: 0.5px solid #e0e0dc;
}
div[data-testid="metric-container"] {
    background: #ffffff;
    border: 0.5px solid #e4e4e0;
    border-radius: 6px;
    padding: 10px 14px;
}
.stMetric label {
    font-size: 0.68rem !important;
    color: #aaa !important;
    text-transform: uppercase;
    letter-spacing: 0.06em;
}
.stMetric [data-testid="stMetricValue"] {
    font-size: 0.9rem !important;
    font-family: 'Playfair Display', serif;
    color: #1a1a1a !important;
}
footer {visibility: hidden;}
</style>
""", unsafe_allow_html=True)

# ─── Material Database ────────────────────────────────────────────────────────
@st.cache_data
def load_materials():
    data = [
        # Pure Metals (from uploaded Excel)
        ("Beryllium",                   1840,  240,   303,  "Pure Metals"),
        ("Calcium (Rolled)",            1540,   84.8,  23.4, "Pure Metals"),
        ("Cobalt",                      8800,  225,   211,  "Pure Metals"),
        ("Dysprosium",                  8540,  225,    61.4, "Pure Metals"),
        ("Erbium",                      9050,   60,    69.9, "Pure Metals"),
        ("Gadolinium",                  7890,  173,    54.8, "Pure Metals"),
        ("Holmium",                     8800,  221,    64.8, "Pure Metals"),
        ("Lanthanum",                   6170,  125,    36.6, "Pure Metals"),
        ("Lutetium",                    9840,   60,    68.6, "Pure Metals"),
        ("Manganese",                   7440,  241,   159,  "Pure Metals"),
        ("Molybdenum (Stress Relieved)",10200, 415,   330,  "Pure Metals"),
        ("Molybdenum (Recrystallized)", 10200, 241,   330,  "Pure Metals"),
        ("Neodymium",                   7010,  165,    41.4, "Pure Metals"),
        ("Niobium (Annealed)",          8600,  207,   103,  "Pure Metals"),
        ("Rhenium (Annealed)",         21000,  290,   469,  "Pure Metals"),
        ("Scandium",                    3000,  173,    74.4, "Pure Metals"),
        ("Tantalum R05200",            16600,  165,   179,  "Pure Metals"),
        ("Tantalum R05400",            16600,  220,   185,  "Pure Metals"),
        ("Technetium (As-Rolled)",     11500, 1290,   322,  "Pure Metals"),
        ("Technetium (Annealed)",      11500,  320,   322,  "Pure Metals"),
        ("Thorium",                    11300,  144,    73.1, "Pure Metals"),
        ("Tungsten",                   19300,  750,   400,  "Pure Metals"),
        ("Tungsten (Drawn Wire)",      19300,  450,   400,  "Pure Metals"),
        ("Vanadium (Cold Rolled)",      6110,  776,   126,  "Pure Metals"),
        ("Vanadium (Annealed Wire)",    6110,  463,   126,  "Pure Metals"),
        ("Vanadium (Hot Rolled Bar)",   6110,  439,   126,  "Pure Metals"),
        ("Zirconium",                   6530,  230,    94.5, "Pure Metals"),
        ("Yttrium",                     4470,   67,    63.5, "Pure Metals"),
        ("Iron, Fe",                    7870,   50,   200,  "Pure Metals"),
        ("Nickel (Pure)",               8880,   59,   207,  "Pure Metals"),
        ("Cerium",                      6700,   91,    41.4, "Pure Metals"),
        ("Uranium (Cast)",             19100,  200,   190,  "Pure Metals"),
        ("Uranium (Wrought)",          19100,  740,   190,  "Pure Metals"),
        # Steels
        ("AISI 1000 Steel",             7800,  165,   186,  "Steels"),
        ("Low Carbon Steel",            7750,  140,   183,  "Steels"),
        ("Medium Carbon Steel",         7750,  230,   187,  "Steels"),
        ("High Carbon Steel",           7850,  275,   200,  "Steels"),
        ("AISI 4000 Steel",             7750,  150,   192,  "Steels"),
        ("AISI 5000 Steel",             7800,  275,   200,  "Steels"),
        ("AISI 6000 Steel",             7850,  415,   205,  "Steels"),
        ("AISI 8000 Steel",             7750,  240,   187,  "Steels"),
        ("AISI 9000 Steel",             7750,  400,   200,  "Steels"),
        ("Chrome-moly Steel",           7310,  275,   193,  "Steels"),
        ("Maraging Steel",              6600,  655,   115,  "Steels"),
        ("Low Alloy Steel",             7500,  110,   183,  "Steels"),
        ("Cast Iron (Gray)",            6800,   65.5,  62.1, "Steels"),
        ("Cast Iron (Ductile)",         6640,  172,    63,  "Steels"),
        ("304 Stainless Steel",         7930,  215,   193,  "Steels"),
        ("316 Stainless Steel",         8000,  170,   193,  "Steels"),
        ("17-4 PH Stainless",           7780, 1170,   197,  "Steels"),
        ("H13 Tool Steel",              7750, 1380,   215,  "Steels"),
        ("EN24 Steel",                  7850,  750,   200,  "Steels"),
        ("EN8 Steel",                   7850,  450,   200,  "Steels"),
        ("Medium Alloy Steel",          6600,  203,   200,  "Steels"),
        # Aluminum Alloys
        ("Al 6061-T6",                  2700,  276,    69,  "Al Alloys"),
        ("Al 7075-T6",                  2810,  503,    72,  "Al Alloys"),
        ("Al 2024-T4",                  2780,  324,    73,  "Al Alloys"),
        ("Al 2014-T6",                  2800,  414,    72,  "Al Alloys"),
        ("Al 5052-H32",                 2680,  193,    70,  "Al Alloys"),
        ("Al 1100 (Annealed)",          2710,   34.5,  69,  "Al Alloys"),
        ("Al 3003-H14",                 2730,  145,    69,  "Al Alloys"),
        ("Al 6082-T6",                  2710,  260,    70,  "Al Alloys"),
        # Titanium Alloys
        ("Ti-6Al-4V",                   4430,  830,   114,  "Ti Alloys"),
        ("Ti-3Al-2.5V",                 4480,  620,   105,  "Ti Alloys"),
        ("Ti Grade 2",                  4510,  275,   103,  "Ti Alloys"),
        ("Ti Grade 5 (Annealed)",       4430,  760,   114,  "Ti Alloys"),
        ("Titanium (Pure)",             4500,  140,   116,  "Ti Alloys"),
        # Nickel Alloys
        ("Inconel 625",                 8440,  490,   208,  "Ni Alloys"),
        ("Inconel 718",                 8220, 1030,   200,  "Ni Alloys"),
        ("Hastelloy C-276",             8890,  283,   205,  "Ni Alloys"),
        ("Nimonic 90",                  8180,  780,   220,  "Ni Alloys"),
        # Copper Alloys
        ("Copper (Annealed)",           8930,   33.3, 110,  "Cu Alloys"),
        ("Copper (Cold Drawn)",         8930,  333,   110,  "Cu Alloys"),
        ("Brass 70/30",                 8530,  200,   110,  "Cu Alloys"),
        ("Bronze (Tin)",                8800,  140,   115,  "Cu Alloys"),
        # Magnesium Alloys
        ("Mg (Sand Cast)",              1740,   21,    44,  "Mg Alloys"),
        ("Mg (Extruded)",               1740,   69,    44,  "Mg Alloys"),
        ("Mg (Hard-Rolled)",            1740,  115,    44,  "Mg Alloys"),
        ("Mg (Annealed Sheet)",         1740,   90,    44,  "Mg Alloys"),
        ("Mg Alloy AZ31B",              1770,  200,    45,  "Mg Alloys"),
        # Composites
        ("CFRP (Unidirectional)",       1550,  300,   140,  "Composites"),
        ("GFRP (Woven Epoxy)",          1900,  100,    40,  "Composites"),
        ("Kevlar/Epoxy",                1380,  280,    76,  "Composites"),
        ("Carbon/Carbon",               1900,  350,   100,  "Composites"),
        # Ceramics
        ("Alumina (Al2O3)",             3950,  250,   380,  "Ceramics"),
        ("Silicon Carbide",             3200,  300,   410,  "Ceramics"),
        ("Silicon Nitride",             3300,  600,   310,  "Ceramics"),
        ("Soda-Lime Glass",             2500,   50,    70,  "Ceramics"),
        ("Boron Carbide",               2520,  490,   450,  "Ceramics"),
        # Polymers
        ("Nylon (PA6)",                 1130,   50,     2.5, "Polymers"),
        ("Polypropylene",                905,   25,     1.5, "Polymers"),
        ("ABS",                         1060,   40,     2.3, "Polymers"),
        ("PEEK",                        1310,   91,     3.7, "Polymers"),
        ("Polycarbonate",               1200,   60,     2.4, "Polymers"),
        # Natural
        ("Oak (Parallel grain)",         690,   52,    12,  "Natural"),
        ("Pine (Structural)",            500,   30,    10,  "Natural"),
        ("Bamboo",                       700,   80,    18,  "Natural"),
        # ── NEW MATERIALS FROM CSV ────────────────────────────────────────────
        # Steels
        ("AISI 1018 T6", 8019.0, 493.0, 205.6, "Steels"),
        ("AISI 1045 Cold Worked", 7762.0, 450.0, 191.2, "Steels"),
        ("AISI 4140 Heat Treated", 7833.0, 429.0, 203.0, "Steels"),
        ("AISI 4340 Cold Worked", 8088.0, 1532.0, 194.2, "Steels"),
        ("Stainless 304 Heat Treated", 8097.0, 1188.0, 202.2, "Steels"),
        ("Stainless 316 Cold Worked", 7873.0, 666.0, 202.2, "Steels"),
        ("Tool Steel O1 Annealed", 7719.0, 1758.0, 194.7, "Steels"),
        ("Maraging Steel Aged", 8014.0, 519.0, 200.3, "Steels"),
        ("Spring Steel 1095 Heat Treated", 7887.0, 1576.0, 203.6, "Steels"),
        ("AISI 52100", 7726.0, 1718.0, 209.3, "Steels"),
        ("AISI 316L Annealed", 7854.0, 226.0, 194.6, "Steels"),
        ("AISI 17-4PH Q&T", 7876.0, 395.0, 199.9, "Steels"),
        ("Carbon Steel C45 T6", 7769.0, 826.0, 193.6, "Steels"),
        ("High Speed Steel M2 Q&T", 7825.0, 1032.0, 200.9, "Steels"),
        ("AISI 8620 Aged", 7713.0, 1548.0, 199.0, "Steels"),
        ("AISI 9310 Annealed", 8058.0, 1157.0, 208.4, "Steels"),
        ("Tool Steel D2 Heat Treated", 7928.0, 1033.0, 209.2, "Steels"),
        ("AISI 440C Cold Worked", 7855.0, 634.0, 206.6, "Steels"),
        ("Low Alloy Steel 4130 Annealed", 8086.0, 1171.0, 195.5, "Steels"),
        ("HY-80 Steel Cold Worked", 8021.0, 319.0, 209.7, "Steels"),
        ("AISI 304L Heat Treated", 7858.0, 670.0, 190.3, "Steels"),
        ("Duplex 2205 Normalized", 7983.0, 1366.0, 205.4, "Steels"),
        ("AISI 321 Cold Worked", 8071.0, 1242.0, 208.3, "Steels"),
        ("AISI 347", 7949.0, 729.0, 191.3, "Steels"),
        ("AISI 410 T6", 7968.0, 1265.0, 201.8, "Steels"),
        ("AISI 420 Aged", 8055.0, 956.0, 192.4, "Steels"),
        ("AISI 430 Aged", 8040.0, 1355.0, 194.7, "Steels"),
        ("Spring Steel Music Wire Aged", 7898.0, 1036.0, 198.6, "Steels"),
        ("AISI 5160 Annealed", 7876.0, 523.0, 207.9, "Steels"),
        ("AISI 6150", 7826.0, 1014.0, 208.2, "Steels"),
        ("AISI E52100 T6", 7942.0, 1064.0, 194.1, "Steels"),
        ("AISI 4340M Cold Worked", 7731.0, 664.0, 193.2, "Steels"),
        ("AISI 300M Annealed", 7950.0, 673.0, 192.1, "Steels"),
        ("AISI 9310V Q&T", 8021.0, 499.0, 207.9, "Steels"),
        # Aluminum Alloys
        ("1100-O Normalized", 2765.0, 111.0, 70.5, "Aluminum Alloys"),
        ("2024-T3 Aged", 2722.0, 164.0, 71.0, "Aluminum Alloys"),
        ("2024-T4 Q&T", 2771.0, 202.0, 69.2, "Aluminum Alloys"),
        ("6061-T6 Normalized", 2783.0, 161.0, 68.8, "Aluminum Alloys"),
        ("6061-T4 Q&T", 2749.0, 134.0, 69.5, "Aluminum Alloys"),
        ("7075-T6 Heat Treated", 2841.0, 232.0, 74.8, "Aluminum Alloys"),
        ("7075-T651 Q&T", 2749.0, 398.0, 73.0, "Aluminum Alloys"),
        ("5052-H32 Cold Worked", 2757.0, 68.0, 72.3, "Aluminum Alloys"),
        ("5083-H116 Annealed", 2782.0, 67.0, 70.4, "Aluminum Alloys"),
        ("Al-Li 2090", 2748.0, 122.0, 71.4, "Aluminum Alloys"),
        ("Al-Li 2195 Heat Treated", 2811.0, 346.0, 68.6, "Aluminum Alloys"),
        ("356-T6 Cast Heat Treated", 2748.0, 414.0, 70.6, "Aluminum Alloys"),
        ("A356-T6 Q&T", 2897.0, 249.0, 73.7, "Aluminum Alloys"),
        ("Al 2219-T87 Heat Treated", 2867.0, 210.0, 69.3, "Aluminum Alloys"),
        ("Al 2618-T6 Cold Worked", 2872.0, 213.0, 69.5, "Aluminum Alloys"),
        ("Al 7050-T7451 Annealed", 2802.0, 163.0, 72.5, "Aluminum Alloys"),
        ("Al 7175-T736 Q&T", 2888.0, 249.0, 71.6, "Aluminum Alloys"),
        ("Al 2014-T6 Heat Treated", 2728.0, 221.0, 68.8, "Aluminum Alloys"),
        ("Al 3003-H14 T6", 2808.0, 398.0, 69.6, "Aluminum Alloys"),
        ("Al 5005-H32 Heat Treated", 2863.0, 328.0, 71.7, "Aluminum Alloys"),
        ("Al 5456-H321 Annealed", 2899.0, 533.0, 71.9, "Aluminum Alloys"),
        ("Al 5356 Heat Treated", 2827.0, 220.0, 70.4, "Aluminum Alloys"),
        ("Al 5183 Heat Treated", 2869.0, 478.0, 70.8, "Aluminum Alloys"),
        ("AlMg3", 2828.0, 92.0, 69.1, "Aluminum Alloys"),
        ("Al 6082-T6 Aged", 2834.0, 340.0, 70.6, "Aluminum Alloys"),
        ("Al 5754-H22", 2833.0, 53.0, 69.1, "Aluminum Alloys"),
        ("Al 5086-H34 Annealed", 2797.0, 274.0, 75.0, "Aluminum Alloys"),
        ("Al 6063-T6 Q&T", 2842.0, 169.0, 70.3, "Aluminum Alloys"),
        ("Al 6463-T6 Q&T", 2773.0, 422.0, 73.0, "Aluminum Alloys"),
        # Titanium Alloys
        ("Ti-6Al-4V Heat Treated", 4514.0, 475.0, 108.7, "Titanium Alloys"),
        ("Ti-6Al-4V ELI T6", 4450.0, 872.0, 114.8, "Titanium Alloys"),
        ("Ti-5Al-2.5Sn Normalized", 4578.0, 905.0, 112.9, "Titanium Alloys"),
        ("Ti-3Al-2.5V Aged", 4529.0, 935.0, 113.6, "Titanium Alloys"),
        ("Ti-15V-3Cr-3Al-3Sn Q&T", 4544.0, 625.0, 105.2, "Titanium Alloys"),
        ("Beta C Ti", 4409.0, 1196.0, 109.7, "Titanium Alloys"),
        ("Ti-10V-2Fe-3Al Aged", 4583.0, 696.0, 105.2, "Titanium Alloys"),
        ("Ti-8Al-1Mo-1V Heat Treated", 4466.0, 842.0, 110.7, "Titanium Alloys"),
        ("Ti-6Al-2Sn-4Zr-6Mo Q&T", 4571.0, 636.0, 108.9, "Titanium Alloys"),
        ("Titanium Alloys 10 T6", 4454.0, 788.0, 108.7, "Titanium Alloys"),
        ("Titanium Alloys 11 Annealed", 4587.0, 957.0, 110.7, "Titanium Alloys"),
        ("Titanium Alloys 12 Heat Treated", 4442.0, 937.0, 108.6, "Titanium Alloys"),
        ("Titanium Alloys 13 T6", 4504.0, 1102.0, 112.4, "Titanium Alloys"),
        ("Titanium Alloys 14", 4427.0, 967.0, 110.5, "Titanium Alloys"),
        ("Titanium Alloys 15 Annealed", 4562.0, 1048.0, 113.7, "Titanium Alloys"),
        ("Titanium Alloys 16 Cold Worked", 4416.0, 404.0, 111.3, "Titanium Alloys"),
        ("Titanium Alloys 17 Q&T", 4530.0, 962.0, 113.0, "Titanium Alloys"),
        ("Titanium Alloys 18 Q&T", 4577.0, 422.0, 110.8, "Titanium Alloys"),
        ("Titanium Alloys 19 Heat Treated", 4516.0, 429.0, 109.7, "Titanium Alloys"),
        ("Titanium Alloys 20 T6", 4596.0, 1071.0, 113.6, "Titanium Alloys"),
        ("Titanium Alloys 21", 4407.0, 1058.0, 108.6, "Titanium Alloys"),
        ("Titanium Alloys 22 Q&T", 4465.0, 1062.0, 107.7, "Titanium Alloys"),
        # Nickel Alloys
        ("Inconel 718 Q&T", 8498.0, 394.0, 191.0, "Nickel Alloys"),
        ("Inconel 625 Q&T", 8329.0, 1069.0, 192.8, "Nickel Alloys"),
        ("Inconel 718 Heat Treated", 8781.0, 868.0, 196.5, "Nickel Alloys"),
        ("Hastelloy X", 8319.0, 777.0, 204.9, "Nickel Alloys"),
        ("Monel 400 Annealed", 8020.0, 1359.0, 206.7, "Nickel Alloys"),
        ("Nimonic 80A", 8551.0, 364.0, 208.3, "Nickel Alloys"),
        ("Rene 41 T6", 8200.0, 904.0, 204.3, "Nickel Alloys"),
        ("Incoloy 800H Heat Treated", 8748.0, 1002.0, 200.3, "Nickel Alloys"),
        ("Inconel 601 Heat Treated", 8443.0, 973.0, 198.4, "Nickel Alloys"),
        ("Alloy 825 Q&T", 8453.0, 475.0, 192.4, "Nickel Alloys"),
        ("Nickel Alloys 11 Cold Worked", 8093.0, 351.0, 190.8, "Nickel Alloys"),
        ("Nickel Alloys 12 Aged", 8784.0, 493.0, 190.3, "Nickel Alloys"),
        ("Nickel Alloys 13 Annealed", 8393.0, 821.0, 193.5, "Nickel Alloys"),
        ("Nickel Alloys 14 Aged", 8520.0, 353.0, 209.0, "Nickel Alloys"),
        ("Nickel Alloys 15 Q&T", 8036.0, 712.0, 202.5, "Nickel Alloys"),
        ("Nickel Alloys 16 Annealed", 8401.0, 893.0, 203.7, "Nickel Alloys"),
        ("Nickel Alloys 17 Heat Treated", 8056.0, 1007.0, 190.5, "Nickel Alloys"),
        ("Nickel Alloys 18 Heat Treated", 8509.0, 1181.0, 203.5, "Nickel Alloys"),
        ("Nickel Alloys 19 Normalized", 8515.0, 804.0, 200.9, "Nickel Alloys"),
        ("Nickel Alloys 20 Cold Worked", 8501.0, 1202.0, 203.0, "Nickel Alloys"),
        ("Nickel Alloys 21 Normalized", 8157.0, 376.0, 192.0, "Nickel Alloys"),
        ("Nickel Alloys 22 Annealed", 8031.0, 980.0, 196.7, "Nickel Alloys"),
        # Copper Alloys
        ("C11000 Annealed", 8900.0, 430.0, 110.5, "Copper Alloys"),
        ("C10100 Annealed", 8900.0, 273.0, 123.9, "Copper Alloys"),
        ("C26000 Brass Annealed", 8900.0, 445.0, 124.7, "Copper Alloys"),
        ("C36000 Free Cut Brass Cold Worked", 8900.0, 297.0, 118.5, "Copper Alloys"),
        ("C70600 Bronze Heat Treated", 8900.0, 496.0, 118.3, "Copper Alloys"),
        ("C17200 Beryllium Copper Annealed", 8900.0, 311.0, 127.3, "Copper Alloys"),
        ("C18200 Cu-Cr Heat Treated", 8900.0, 243.0, 125.0, "Copper Alloys"),
        ("C19400", 8900.0, 220.0, 120.7, "Copper Alloys"),
        ("Copper Alloys 9 Q&T", 8900.0, 194.0, 127.9, "Copper Alloys"),
        ("Copper Alloys 10", 8900.0, 481.0, 126.9, "Copper Alloys"),
        ("Copper Alloys 11", 8900.0, 478.0, 129.0, "Copper Alloys"),
        ("Copper Alloys 12 Normalized", 8900.0, 87.0, 111.8, "Copper Alloys"),
        ("Copper Alloys 13 Q&T", 8900.0, 353.0, 125.0, "Copper Alloys"),
        ("Copper Alloys 14 T6", 8900.0, 101.0, 128.6, "Copper Alloys"),
        ("Copper Alloys 15 Annealed", 8900.0, 297.0, 118.8, "Copper Alloys"),
        ("Copper Alloys 16 T6", 8900.0, 368.0, 129.4, "Copper Alloys"),
        ("Copper Alloys 17", 8900.0, 328.0, 112.0, "Copper Alloys"),
        ("Copper Alloys 18 T6", 8900.0, 150.0, 117.9, "Copper Alloys"),
        ("Copper Alloys 19 Normalized", 8900.0, 87.0, 111.7, "Copper Alloys"),
        ("Copper Alloys 20 Normalized", 8900.0, 438.0, 127.6, "Copper Alloys"),
        ("Copper Alloys 21", 8900.0, 494.0, 125.1, "Copper Alloys"),
        ("Copper Alloys 22 Aged", 8900.0, 267.0, 117.6, "Copper Alloys"),
        # Magnesium Alloys
        ("AZ31B T6", 1785.0, 281.0, 42.3, "Magnesium Alloys"),
        ("AZ61A Normalized", 1751.0, 181.0, 43.7, "Magnesium Alloys"),
        ("AZ80A Q&T", 1724.0, 124.0, 43.9, "Magnesium Alloys"),
        ("ZK60A", 1836.0, 148.0, 43.2, "Magnesium Alloys"),
        ("WE43 Q&T", 1757.0, 274.0, 42.7, "Magnesium Alloys"),
        ("AM60B Aged", 1860.0, 296.0, 43.7, "Magnesium Alloys"),
        ("Magnesium Alloys 7 T6", 1878.0, 206.0, 45.0, "Magnesium Alloys"),
        ("Magnesium Alloys 8 Cold Worked", 1751.0, 239.0, 42.2, "Magnesium Alloys"),
        ("Magnesium Alloys 9 T6", 1826.0, 239.0, 43.4, "Magnesium Alloys"),
        ("Magnesium Alloys 10 Cold Worked", 1839.0, 177.0, 44.2, "Magnesium Alloys"),
        ("Magnesium Alloys 11 Normalized", 1756.0, 290.0, 44.7, "Magnesium Alloys"),
        ("Magnesium Alloys 12 Q&T", 1721.0, 167.0, 42.5, "Magnesium Alloys"),
        ("Magnesium Alloys 13 Q&T", 1793.0, 171.0, 43.8, "Magnesium Alloys"),
        ("Magnesium Alloys 14 Q&T", 1772.0, 152.0, 43.4, "Magnesium Alloys"),
        ("Magnesium Alloys 15 T6", 1807.0, 162.0, 44.4, "Magnesium Alloys"),
        ("Magnesium Alloys 16 Q&T", 1754.0, 127.0, 42.2, "Magnesium Alloys"),
        ("Magnesium Alloys 17 Aged", 1890.0, 245.0, 43.8, "Magnesium Alloys"),
        ("Magnesium Alloys 18 Annealed", 1717.0, 275.0, 43.7, "Magnesium Alloys"),
        ("Magnesium Alloys 19 Cold Worked", 1705.0, 175.0, 44.4, "Magnesium Alloys"),
        ("Magnesium Alloys 20 Heat Treated", 1897.0, 175.0, 44.2, "Magnesium Alloys"),
        ("Magnesium Alloys 21", 1894.0, 268.0, 44.5, "Magnesium Alloys"),
        ("Magnesium Alloys 22 Annealed", 1707.0, 127.0, 42.0, "Magnesium Alloys"),
        # Polymers
        ("HDPE T6", 1332.0, 67.0, 4.0, "Polymers"),
        ("LDPE Aged", 1357.0, 51.0, 3.2, "Polymers"),
        ("PP Annealed", 1325.0, 27.0, 2.4, "Polymers"),
        ("PVC Aged", 1026.0, 29.0, 1.6, "Polymers"),
        ("PS", 1236.0, 53.0, 2.1, "Polymers"),
        ("ABS Heat Treated", 911.0, 45.0, 2.4, "Polymers"),
        ("PET Normalized", 1160.0, 70.0, 2.7, "Polymers"),
        ("PC Cold Worked", 944.0, 65.0, 2.8, "Polymers"),
        ("PMMA T6", 914.0, 63.0, 2.9, "Polymers"),
        ("Polymers 10 Annealed", 1303.0, 73.0, 2.9, "Polymers"),
        ("Polymers 11 Annealed", 1075.0, 51.0, 2.2, "Polymers"),
        ("Polymers 12 Normalized", 946.0, 61.0, 2.6, "Polymers"),
        ("Polymers 13", 1292.0, 38.0, 2.9, "Polymers"),
        ("Polymers 14 Normalized", 1249.0, 66.0, 2.4, "Polymers"),
        ("Polymers 15", 1146.0, 28.0, 2.4, "Polymers"),
        ("Polymers 16 Annealed", 1210.0, 34.0, 1.6, "Polymers"),
        ("Polymers 17 Normalized", 1020.0, 15.0, 1.4, "Polymers"),
        ("Polymers 18 T6", 1192.0, 38.0, 3.1, "Polymers"),
        ("Polymers 19 Q&T", 991.0, 34.0, 3.7, "Polymers"),
        ("Polymers 20 Normalized", 1158.0, 78.0, 2.8, "Polymers"),
        ("Polymers 21 Normalized", 920.0, 22.0, 1.8, "Polymers"),
        ("Polymers 22 Cold Worked", 916.0, 48.0, 2.6, "Polymers"),
        # Engineering Plastics
        ("Nylon 6 Q&T", 1203.0, 69.0, 3.5, "Engineering Plastics"),
        ("Nylon 6/6 Cold Worked", 1261.0, 47.0, 3.4, "Engineering Plastics"),
        ("PEEK Aged", 1141.0, 110.0, 4.8, "Engineering Plastics"),
        ("PTFE Cold Worked", 1101.0, 109.0, 2.3, "Engineering Plastics"),
        ("POM Normalized", 1192.0, 57.0, 3.1, "Engineering Plastics"),
        ("PPS Aged", 1218.0, 101.0, 3.6, "Engineering Plastics"),
        ("PAI Annealed", 1474.0, 43.0, 2.8, "Engineering Plastics"),
        ("PEI T6", 1444.0, 108.0, 4.2, "Engineering Plastics"),
        ("PSU Q&T", 1154.0, 76.0, 3.6, "Engineering Plastics"),
        ("PES T6", 1152.0, 99.0, 2.5, "Engineering Plastics"),
        ("Engineering Plastics 11 T6", 1261.0, 57.0, 3.0, "Engineering Plastics"),
        ("Engineering Plastics 12 Q&T", 1217.0, 67.0, 3.4, "Engineering Plastics"),
        ("Engineering Plastics 13 Annealed", 1495.0, 80.0, 2.3, "Engineering Plastics"),
        ("Engineering Plastics 14 T6", 1468.0, 85.0, 3.8, "Engineering Plastics"),
        ("Engineering Plastics 15 Q&T", 1164.0, 63.0, 3.1, "Engineering Plastics"),
        ("Engineering Plastics 16 Annealed", 1404.0, 60.0, 3.5, "Engineering Plastics"),
        ("Engineering Plastics 17 Aged", 1403.0, 59.0, 2.3, "Engineering Plastics"),
        ("Engineering Plastics 18 Aged", 1283.0, 79.0, 4.6, "Engineering Plastics"),
        ("Engineering Plastics 19 Aged", 1243.0, 54.0, 4.7, "Engineering Plastics"),
        ("Engineering Plastics 20 T6", 1126.0, 41.0, 4.1, "Engineering Plastics"),
        ("Engineering Plastics 21 Heat Treated", 1156.0, 72.0, 4.9, "Engineering Plastics"),
        ("Engineering Plastics 22 Q&T", 1103.0, 118.0, 3.5, "Engineering Plastics"),
        # Ceramics
        ("Alumina 96% Aged", 3370.0, 944.0, 339.2, "Ceramics"),
        ("Alumina 99% Heat Treated", 3063.0, 871.0, 251.3, "Ceramics"),
        ("Silicon Carbide Annealed", 2818.0, 540.0, 326.9, "Ceramics"),
        ("Zirconia Y-PSZ Aged", 3230.0, 323.0, 320.3, "Ceramics"),
        ("Steatite Normalized", 3250.0, 495.0, 313.6, "Ceramics"),
        ("Cordierite Cold Worked", 2401.0, 992.0, 280.6, "Ceramics"),
        ("Boron Carbide Annealed", 2441.0, 311.0, 200.7, "Ceramics"),
        ("Tungsten Carbide", 3253.0, 577.0, 303.0, "Ceramics"),
        ("Ceramics 10 Aged", 2471.0, 881.0, 386.5, "Ceramics"),
        ("Ceramics 11 Annealed", 2499.0, 785.0, 434.6, "Ceramics"),
        ("Ceramics 12 Q&T", 2907.0, 941.0, 380.4, "Ceramics"),
        ("Ceramics 13 Q&T", 3647.0, 312.0, 398.8, "Ceramics"),
        ("Ceramics 14 Aged", 3579.0, 860.0, 246.6, "Ceramics"),
        ("Ceramics 15 Normalized", 3364.0, 618.0, 289.7, "Ceramics"),
        ("Ceramics 16 Cold Worked", 3241.0, 746.0, 313.0, "Ceramics"),
        ("Ceramics 17 Heat Treated", 2903.0, 570.0, 275.3, "Ceramics"),
        ("Ceramics 18 T6", 3002.0, 662.0, 288.8, "Ceramics"),
        ("Ceramics 19 T6", 2914.0, 635.0, 426.6, "Ceramics"),
        ("Ceramics 20 Normalized", 3169.0, 545.0, 283.2, "Ceramics"),
        ("Ceramics 21 Normalized", 2836.0, 311.0, 398.5, "Ceramics"),
        ("Ceramics 22 Cold Worked", 3093.0, 793.0, 343.3, "Ceramics"),
        # Composites
        ("CFRP Uni Cold Worked", 1491.0, 674.0, 87.3, "Composites"),
        ("CFRP Quasi T6", 1486.0, 545.0, 157.1, "Composites"),
        ("GFRP Cold Worked", 1926.0, 710.0, 173.2, "Composites"),
        ("Kevlar 49 T6", 1627.0, 848.0, 140.6, "Composites"),
        ("CFRP Long T6", 1878.0, 480.0, 84.4, "Composites"),
        ("GFRP Chopped Q&T", 1863.0, 315.0, 139.8, "Composites"),
        ("Hybrid CF/Glass Q&T", 1726.0, 602.0, 101.9, "Composites"),
        ("Composites 8 Normalized", 1975.0, 711.0, 84.1, "Composites"),
        ("Composites 9 T6", 1677.0, 1437.0, 73.0, "Composites"),
        ("Composites 10 Cold Worked", 1483.0, 421.0, 88.4, "Composites"),
        ("Composites 11 Heat Treated", 1923.0, 1419.0, 134.8, "Composites"),
        ("Composites 12 Q&T", 1874.0, 328.0, 147.7, "Composites"),
        ("Composites 13", 1746.0, 1028.0, 113.6, "Composites"),
        ("Composites 14 Cold Worked", 1463.0, 1309.0, 186.6, "Composites"),
        ("Composites 15", 1468.0, 1482.0, 175.8, "Composites"),
        ("Composites 16 Aged", 1902.0, 699.0, 96.7, "Composites"),
        ("Composites 17 Normalized", 1755.0, 779.0, 58.2, "Composites"),
        ("Composites 18", 1523.0, 1245.0, 140.6, "Composites"),
        ("Composites 19 Normalized", 1639.0, 945.0, 188.0, "Composites"),
        ("Composites 20 Annealed", 1679.0, 877.0, 187.8, "Composites"),
        ("Composites 21 Heat Treated", 1535.0, 843.0, 71.1, "Composites"),
        ("Composites 22 Heat Treated", 1747.0, 499.0, 55.1, "Composites"),
        # Natural Materials
        ("Oak Wood", 799.0, 125.0, 14.5, "Natural Materials"),
        ("Pine Wood Q&T", 634.0, 113.0, 19.6, "Natural Materials"),
        ("Balsa Wood", 564.0, 95.0, 6.3, "Natural Materials"),
        ("Bamboo Cold Worked", 603.0, 74.0, 9.6, "Natural Materials"),
        ("Hemp Fiber Aged", 1225.0, 58.0, 18.5, "Natural Materials"),
        ("Flax Fiber Heat Treated", 915.0, 132.0, 10.7, "Natural Materials"),
        ("Cork Heat Treated", 1021.0, 32.0, 16.6, "Natural Materials"),
        ("Natural Materials 8 T6", 980.0, 116.0, 12.2, "Natural Materials"),
        ("Natural Materials 9 Aged", 1016.0, 48.0, 7.7, "Natural Materials"),
        ("Natural Materials 10 Cold Worked", 483.0, 156.0, 9.1, "Natural Materials"),
        ("Natural Materials 11 Normalized", 1108.0, 94.0, 5.4, "Natural Materials"),
        ("Natural Materials 12 Q&T", 1324.0, 176.0, 11.1, "Natural Materials"),
        ("Natural Materials 13", 644.0, 62.0, 15.1, "Natural Materials"),
        ("Natural Materials 14 Cold Worked", 1055.0, 81.0, 13.5, "Natural Materials"),
        ("Natural Materials 15 Normalized", 1118.0, 63.0, 6.5, "Natural Materials"),
        ("Natural Materials 16 Heat Treated", 1488.0, 129.0, 17.1, "Natural Materials"),
        ("Natural Materials 17 Heat Treated", 837.0, 140.0, 8.1, "Natural Materials"),
        ("Natural Materials 18 T6", 756.0, 36.0, 14.5, "Natural Materials"),
        ("Natural Materials 19", 629.0, 25.0, 7.7, "Natural Materials"),
        ("Natural Materials 20 Q&T", 1107.0, 147.0, 18.7, "Natural Materials"),
        ("Natural Materials 21 Cold Worked", 776.0, 67.0, 10.7, "Natural Materials"),
        ("Natural Materials 22 T6", 438.0, 170.0, 10.2, "Natural Materials"),
        # Foams
        ("PU Foam 32kg Heat Treated", 179.0, 9.0, 0.2, "Foams"),
        ("PU Foam 96kg Q&T", 293.0, 16.0, 0.1, "Foams"),
        ("Al Foam 0.2g Aged", 162.0, 18.0, 0.4, "Foams"),
        ("Al Foam 0.8g", 161.0, 11.0, 0.4, "Foams"),
        ("PVC Foam Annealed", 201.0, 6.0, 0.1, "Foams"),
        ("PMI Foam Normalized", 144.0, 4.0, 0.5, "Foams"),
        ("Foams 7 Annealed", 104.0, 1.0, 0.5, "Foams"),
        ("Foams 8 Cold Worked", 250.0, 10.0, 0.0, "Foams"),
        ("Foams 9 Cold Worked", 206.0, 17.0, 0.1, "Foams"),
        ("Foams 10 Annealed", 68.0, 6.0, 0.1, "Foams"),
        ("Foams 11 Normalized", 191.0, 12.0, 0.3, "Foams"),
        ("Foams 12 T6", 185.0, 17.0, 0.2, "Foams"),
        ("Foams 13 Aged", 170.0, 2.0, 0.1, "Foams"),
        ("Foams 14 Normalized", 80.0, 3.0, 0.4, "Foams"),
        ("Foams 15 Cold Worked", 135.0, 6.0, 0.2, "Foams"),
        ("Foams 16", 225.0, 13.0, 0.5, "Foams"),
        ("Foams 17 T6", 209.0, 19.0, 0.4, "Foams"),
        ("Foams 18", 103.0, 11.0, 0.1, "Foams"),
        ("Foams 19 Q&T", 44.0, 10.0, 0.3, "Foams"),
        ("Foams 20 Annealed", 198.0, 10.0, 0.2, "Foams"),
        ("Foams 21 Heat Treated", 227.0, 10.0, 0.3, "Foams"),
        ("Foams 22 Annealed", 154.0, 2.0, 0.0, "Foams"),
        # Special Materials
        ("SiC Whisker Q&T", 12390.0, 617.0, 323.8, "Special Materials"),
        ("Graphite Normalized", 6650.0, 1634.0, 483.7, "Special Materials"),
        ("Concrete", 16249.0, 947.0, 149.6, "Special Materials"),
        ("Sand Cast Al Aged", 16368.0, 1541.0, 344.7, "Special Materials"),
        ("Die Cast Zn", 11848.0, 1415.0, 435.2, "Special Materials"),
        ("Special Materials 6", 15541.0, 1329.0, 368.1, "Special Materials"),
        ("Special Materials 7", 16155.0, 175.0, 373.4, "Special Materials"),
        ("Special Materials 8 T6", 16990.0, 1156.0, 273.5, "Special Materials"),
        ("Special Materials 9 T6", 2413.0, 1425.0, 197.9, "Special Materials"),
        ("Special Materials 10 Heat Treated", 3641.0, 901.0, 412.0, "Special Materials"),
        ("Special Materials 11 T6", 14917.0, 1705.0, 207.2, "Special Materials"),
        ("Special Materials 12 Annealed", 11633.0, 1335.0, 226.8, "Special Materials"),
        ("Special Materials 13 Q&T", 3721.0, 246.0, 369.4, "Special Materials"),
        ("Special Materials 14 Heat Treated", 8560.0, 869.0, 316.1, "Special Materials"),
        ("Special Materials 15 Heat Treated", 10046.0, 1602.0, 207.1, "Special Materials"),
        ("Special Materials 16 Annealed", 9755.0, 911.0, 447.0, "Special Materials"),
        ("Special Materials 17 Annealed", 2268.0, 1753.0, 79.1, "Special Materials"),
        ("TRIP800 Steel", 7850, 520, 210, "Advanced Steels"),
("TWIP Steel Fe-22Mn-0.6C", 7800, 450, 195, "Advanced Steels"),
("Nanostructured Bainitic Steel", 7800, 1650, 210, "Advanced Steels"),
("Bainitic Steel 0.98C", 7820, 1200, 215, "Advanced Steels"),
("HSLA-80 Steel", 7850, 690, 205, "Advanced Steels"),
("HSLA-X80 Pipeline Steel", 7800, 550, 200, "Advanced Steels"),
("Maraging Steel Grade 250", 8050, 1720, 185, "Advanced Steels"),
("Maraging Steel Grade 300", 8020, 2070, 190, "Advanced Steels"),
("Maraging Steel C250 Aged", 8000, 1700, 182, "Advanced Steels"),
("Maraging Steel 18Ni-1300", 8100, 900, 188, "Advanced Steels"),

("Al-Si12Cu Cast Alloy", 2850, 180, 72, "Aluminum Alloys"),
("Al-Si7Mg T6 Cast", 2680, 240, 71, "Aluminum Alloys"),
("A356.0-T6 Cast Aluminum", 2750, 260, 72, "Aluminum Alloys"),
("Al-Li 2099-T8", 2650, 450, 75, "Aluminum Alloys"),
("Al-Li 2198-T8 Aerospace", 2700, 520, 74, "Aluminum Alloys"),
("Al-Li 1424 Alloy", 2680, 480, 73, "Aluminum Alloys"),
("Al 7050-T7451", 2800, 470, 72, "Aluminum Alloys"),
("Al 7178-T6", 2850, 505, 72, "Aluminum Alloys"),

("Ti-15V-3Cr-3Al-3Sn Beta", 4550, 620, 105, "Titanium Alloys"),
("Ti-Beta C Alloy Aged", 4500, 1190, 110, "Titanium Alloys"),
("Ti-10V-2Fe-3Al Beta", 4600, 690, 106, "Titanium Alloys"),
("Ti-8Al-1Mo-1V STA", 4450, 840, 111, "Titanium Alloys"),
("Ti-6Al-2Sn-4Zr-6Mo", 4570, 640, 109, "Titanium Alloys"),
("Ti-3Al-8V-6Cr-4Mo-4Zr", 4520, 930, 107, "Titanium Alloys"),
("Ti-15Mo-3Nb-3Al", 4500, 800, 108, "Titanium Alloys"),

("Rene 41 Superalloy", 8200, 900, 205, "Nickel Alloys"),
("Rene 88DT PM Alloy", 8500, 1200, 210, "Nickel Alloys"),
("Udimet 720LI", 8400, 1050, 208, "Nickel Alloys"),
("Waspaloy Aged", 8200, 780, 220, "Nickel Alloys"),
("Nimonic C263", 8600, 620, 210, "Nickel Alloys"),
("Rene 95 Powder Metallurgy", 8300, 1300, 212, "Nickel Alloys"),
("Alloy 718SPF", 8250, 1100, 200, "Nickel Alloys"),

("CuCrZr C18150 Aged", 8920, 450, 130, "Copper Alloys"),
("Cu-Ni-Si CW114C", 8900, 600, 125, "Copper Alloys"),
("Cu-Be Co C17510 Peak Aged", 8250, 1400, 128, "Copper Alloys"),
("Cu-Ni-Sn C72900 Spinodal", 8800, 760, 122, "Copper Alloys"),
("Cu-Cr-Nb Alloy", 8900, 550, 126, "Copper Alloys"),
("Cu-Ni-Al C17500 Aged", 8850, 1100, 129, "Copper Alloys"),

("WE43-T6 Mg-RE Alloy", 1820, 250, 44, "Magnesium Alloys"),
("ZE41-T6 Mg Alloy", 1840, 220, 45, "Magnesium Alloys"),
("WE54 Mg Alloy T6", 1780, 280, 44, "Magnesium Alloys"),
("ZK60-T6 Mg-Zn-Zr", 1830, 300, 46, "Magnesium Alloys"),
("QE22 Mg-Ag-RE T6", 1770, 260, 43, "Magnesium Alloys"),
("EV31A Mg-RE T6", 1810, 240, 45, "Magnesium Alloys"),

("PEKK GF50 Reinforced", 1400, 120, 12, "Engineering Plastics"),
("LCP Vectra E130i", 1590, 150, 10, "Engineering Plastics"),
("PPSU 30% GF", 1450, 95, 8, "Engineering Plastics"),
("PAEK PEK HHF", 1320, 110, 9, "Engineering Plastics"),
("PES 30GF", 1470, 105, 7, "Engineering Plastics"),
("PPA 50GF", 1500, 140, 11, "Engineering Plastics"),

("Si3N4 Hot Pressed", 3200, 700, 310, "Ceramics"),
("AlN Hot Pressed", 3300, 450, 320, "Ceramics"),
("ZTA 10% ZrO2", 3900, 850, 380, "Ceramics"),
("Li2O-Al2O2-SiO2 Glass Ceramic", 2600, 200, 95, "Ceramics"),
("Beta-Sialon Ceramic", 3250, 650, 300, "Ceramics"),
("Hydroxyapatite Bio-Ceramic", 3100, 150, 120, "Ceramics"),

("Hybrid CF-GF Epoxy", 1650, 250, 85, "Composites"),
("Thermoplastic PEEK-CF40", 1420, 500, 130, "Composites"),
("Glass Phenolic Laminate", 1800, 120, 35, "Composites"),
("Boron-Epoxy UD", 1950, 1400, 220, "Composites"),
("CFRP Multidirectional", 1520, 400, 120, "Composites"),

("Aluminum Syntactic Foam", 600, 80, 25, "Foams"),
("Steel 316L Metallic Foam", 1200, 45, 12, "Foams"),
("PVC Structural Foam 100kg", 110, 20, 0.8, "Foams"),
("PMI Rohacell 51 Foam", 52, 1.2, 0.07, "Foams"),
("Ti6Al4V Metallic Foam", 800, 60, 18, "Foams"),

("CLT Spruce Cross-Laminated Timber", 500, 35, 11, "Natural Materials"),
("LVL Douglas Fir Veneer Lumber", 580, 50, 13, "Natural Materials"),
("Glulam European Beech", 700, 55, 15, "Natural Materials"),
("Bio-PP Hemp Fiber Composite", 1050, 60, 8, "Natural Materials"),
("Flax-PP 40% Fiber", 1120, 45, 6.5, "Natural Materials"),

("CoCrFeMnNi HEA Cantilever", 7800, 900, 205, "Special Materials"),
("Zr60Cu20Al10Ni10 BMG", 6100, 1200, 95, "Special Materials"),
("Ni50Ti50 SMA Austenite", 6500, 500, 80, "Special Materials"),
("FeMnAlNi HEA FCC", 7900, 850, 200, "Special Materials"),
("Pd40Cu40P20 BMG", 10500, 1400, 98, "Special Materials"),
("NiTiHf HT-SMA", 6400, 600, 82, "Special Materials"),
    ]
    df = pd.DataFrame(data, columns=["Material", "Density_kg_m3", "Yield_MPa", "Modulus_GPa", "Category"])
    df["Strength_Density_Ratio"] = df["Yield_MPa"] / df["Density_kg_m3"]
    return df

DF = load_materials()

CAT_COLORS = {
    "Al Alloys":   "#2b7fcc",
    "Ti Alloys":   "#1a9e75",
    "Steels":      "#888780",
    "Ni Alloys":   "#c97f10",
    "Cu Alloys":   "#b84c20",
    "Mg Alloys":   "#6a5cbf",
    "Composites":  "#b84070",
    "Ceramics":    "#4e8c1a",
    "Polymers":    "#8a5e0a",
    "Pure Metals": "#aaaaaa",
    "Natural":     "#6b4226",
}

# ─── Sidebar ──────────────────────────────────────────────────────────────────
with st.sidebar:
    st.markdown('<div class="main-title">Material Selector</div>', unsafe_allow_html=True)
    st.markdown('<div class="subtitle">Ashby-style chart</div>', unsafe_allow_html=True)

    st.markdown('<div class="section-label">Design Criterion</div>', unsafe_allow_html=True)
    criterion = st.radio(
        label="criterion",
        options=["Strength / Density", "Yield Strength", "Elastic Modulus", "Low Density"],
        index=0,
        label_visibility="collapsed",
    )

    st.divider()

    st.markdown('<div class="section-label">Property Filters</div>', unsafe_allow_html=True)
    min_yield = st.slider("Min. yield strength (MPa)", 0, 1300, 0, 10)
    max_density = st.slider("Max. density (kg/m³)", 500, 22000, 22000, 100)
    max_modulus = st.slider("Max. elastic modulus (GPa)", 1, 500, 500, 5)

    st.divider()

    st.markdown('<div class="section-label">Categories</div>', unsafe_allow_html=True)
    all_cats = sorted(DF["Category"].unique())
    selected_cats = []
    cols_cb = st.columns(2)
    for i, cat in enumerate(all_cats):
        with cols_cb[i % 2]:
            if st.checkbox(cat, value=True, key=f"cat_{cat}"):
                selected_cats.append(cat)

    st.divider()

    st.markdown('<div class="section-label">Chart Axes</div>', unsafe_allow_html=True)
    x_axis = st.selectbox("X axis", ["Density (kg/m³)", "Elastic Modulus (GPa)"], index=0)
    y_axis = st.selectbox("Y axis", ["Yield Strength (MPa)", "Elastic Modulus (GPa)", "Strength/Density"], index=0)
    log_x  = st.toggle("Log scale X", value=True)
    log_y  = st.toggle("Log scale Y", value=True)

# ─── Filter Data ──────────────────────────────────────────────────────────────
filtered = DF[
    DF["Category"].isin(selected_cats) &
    (DF["Yield_MPa"]    >= min_yield) &
    (DF["Density_kg_m3"] <= max_density) &
    (DF["Modulus_GPa"]   <= max_modulus)
].copy()

# Score column for ranking
score_map = {
    "Strength / Density": "Strength_Density_Ratio",
    "Yield Strength":      "Yield_MPa",
    "Elastic Modulus":     "Modulus_GPa",
    "Low Density":         "neg_density",
}
filtered["neg_density"] = -filtered["Density_kg_m3"]
score_col = score_map[criterion]
ranked = filtered.sort_values(score_col, ascending=False).head(10)

# Axis column mapping
axis_col = {
    "Density (kg/m³)":      "Density_kg_m3",
    "Elastic Modulus (GPa)":"Modulus_GPa",
    "Yield Strength (MPa)": "Yield_MPa",
    "Strength/Density":     "Strength_Density_Ratio",
}

# ─── Header ───────────────────────────────────────────────────────────────────
st.markdown('<div class="main-title">Ashby Material Selector</div>', unsafe_allow_html=True)
st.markdown(
    f'<div class="subtitle">Engineering material database &nbsp;·&nbsp; {len(filtered)} of {len(DF)} materials shown</div>',
    unsafe_allow_html=True
)

# ─── Stat Cards ───────────────────────────────────────────────────────────────
if not filtered.empty:
    best_ratio = filtered.loc[filtered["Strength_Density_Ratio"].idxmax()]
    best_yield = filtered.loc[filtered["Yield_MPa"].idxmax()]
    best_mod   = filtered.loc[filtered["Modulus_GPa"].idxmax()]

    c1, c2, c3, c4 = st.columns(4)
    with c1:
        st.metric("Materials shown", len(filtered))
    with c2:
        st.metric("Best strength/density", f"{best_ratio['Strength_Density_Ratio']:.3f}", help=best_ratio["Material"])
    with c3:
        st.metric("Highest yield (MPa)", f"{best_yield['Yield_MPa']:.0f}", help=best_yield["Material"])
    with c4:
        st.metric("Highest modulus (GPa)", f"{best_mod['Modulus_GPa']:.0f}", help=best_mod["Material"])
else:
    st.warning("No materials satisfy the current filters. Try relaxing the constraints.")
    st.stop()

st.markdown("---")

# ─── Ashby Chart ─────────────────────────────────────────────────────────────
col_chart, col_rank = st.columns([3, 1])

with col_chart:
    x_col = axis_col[x_axis]
    y_col = axis_col[y_axis]

    fig = go.Figure()

    for cat in sorted(filtered["Category"].unique()):
        sub = filtered[filtered["Category"] == cat]
        color = CAT_COLORS.get(cat, "#888888")

        fig.add_trace(go.Scatter(
            x=sub[x_col],
            y=sub[y_col],
            mode="markers",
            name=cat,
            marker=dict(
                color=color,
                size=8,
                opacity=0.82,
                line=dict(width=0.6, color="rgba(0,0,0,0.2)"),
            ),
            customdata=sub[["Material", "Density_kg_m3", "Yield_MPa", "Modulus_GPa", "Strength_Density_Ratio"]].values,
            hovertemplate=(
                "<b>%{customdata[0]}</b><br>"
                "Density: %{customdata[1]:,.0f} kg/m³<br>"
                "Yield strength: %{customdata[2]:.0f} MPa<br>"
                "Elastic modulus: %{customdata[3]:.0f} GPa<br>"
                "Strength/density: %{customdata[4]:.4f}<extra></extra>"
            ),
        ))

    fig.update_layout(
        xaxis=dict(
            title=dict(text=x_axis, font=dict(size=12, color="#888")),
            type="log" if log_x else "linear",
            showgrid=True,
            gridcolor="#ebebeb",
            gridwidth=0.5,
            zeroline=False,
            tickfont=dict(size=10, color="#aaa"),
        ),
        yaxis=dict(
            title=dict(text=y_axis, font=dict(size=12, color="#888")),
            type="log" if log_y else "linear",
            showgrid=True,
            gridcolor="#ebebeb",
            gridwidth=0.5,
            zeroline=False,
            tickfont=dict(size=10, color="#aaa"),
        ),
        plot_bgcolor="#fafaf8",
        paper_bgcolor="#fafaf8",
        legend=dict(
            font=dict(size=11, color="#555"),
            bgcolor="rgba(250,250,248,0.9)",
            bordercolor="#e4e4e0",
            borderwidth=0.5,
        ),
        margin=dict(l=60, r=20, t=20, b=60),
        height=480,
        hoverlabel=dict(
            bgcolor="white",
            bordercolor="#ddd",
            font_size=12,
            font_family="Source Sans 3, sans-serif",
        ),
    )

    st.plotly_chart(fig, use_container_width=True)

# ─── Top Ranked Table ────────────────────────────────────────────────────────
with col_rank:
    rank_label = {
        "Strength / Density": "Str/Density",
        "Yield Strength":      "Yield (MPa)",
        "Elastic Modulus":     "Modulus (GPa)",
        "Low Density":         "Density",
    }
    st.markdown(f'<div class="section-label" style="margin-top:4px">Top 10 — {criterion}</div>', unsafe_allow_html=True)

    for i, (_, row) in enumerate(ranked.iterrows()):
        color = CAT_COLORS.get(row["Category"], "#888")
        if criterion == "Strength / Density":
            score_str = f"{row['Strength_Density_Ratio']:.4f}"
        elif criterion == "Yield Strength":
            score_str = f"{row['Yield_MPa']:.0f} MPa"
        elif criterion == "Elastic Modulus":
            score_str = f"{row['Modulus_GPa']:.0f} GPa"
        else:
            score_str = f"{row['Density_kg_m3']:,.0f}"

        st.markdown(f"""
        <div style="display:flex;align-items:flex-start;gap:8px;padding:6px 0;border-bottom:0.5px solid #f0f0ec;">
            <span style="font-size:11px;color:#bbb;min-width:16px;padding-top:2px">{i+1}</span>
            <div style="flex:1;">
                <div style="font-size:12px;color:#1a1a1a;line-height:1.3;display:flex;align-items:center;gap:5px;">
                    <span style="display:inline-block;width:7px;height:7px;border-radius:50%;background:{color};flex-shrink:0;margin-top:2px"></span>
                    {row['Material']}
                </div>
                <div style="font-size:11px;color:#2b7fcc;font-weight:600;margin-top:2px">{score_str}</div>
            </div>
        </div>
        """, unsafe_allow_html=True)

# ─── Full Data Table ──────────────────────────────────────────────────────────
st.markdown("---")
with st.expander("Full material data table"):
    display_df = filtered[[
        "Material", "Category", "Density_kg_m3", "Yield_MPa", "Modulus_GPa", "Strength_Density_Ratio"
    ]].sort_values(score_col, ascending=False).rename(columns={
        "Density_kg_m3":          "Density (kg/m³)",
        "Yield_MPa":              "Yield Strength (MPa)",
        "Modulus_GPa":            "Elastic Modulus (GPa)",
        "Strength_Density_Ratio": "Strength/Density Ratio",
    }).reset_index(drop=True)
    display_df.index += 1

    st.dataframe(
        display_df,
        use_container_width=True,
        height=360,
        column_config={
            "Density (kg/m³)":        st.column_config.NumberColumn(format="%,.0f"),
            "Yield Strength (MPa)":   st.column_config.NumberColumn(format="%.1f"),
            "Elastic Modulus (GPa)":  st.column_config.NumberColumn(format="%.1f"),
            "Strength/Density Ratio": st.column_config.NumberColumn(format="%.4f"),
        }
    )

    csv = display_df.to_csv(index=False).encode("utf-8")
    st.download_button(
        label="Download filtered data as CSV",
        data=csv,
        file_name="ashby_materials_filtered.csv",
        mime="text/csv",
    )