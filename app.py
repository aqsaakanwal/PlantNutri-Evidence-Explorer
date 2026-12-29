
import streamlit as st
import pandas as pd

# =====================================================
# PLANTNUTRI EVIDENCE EXPLORER
# =====================================================

st.set_page_config(
    page_title="PlantNutri Evidence Explorer",
    page_icon="🌱",
    layout="wide"
)

# -------------------- DESIGN --------------------

st.markdown("""
<style>
.block-container {
    padding-top: 1.8rem;
    padding-bottom: 2rem;
}
.hero {
    padding: 1.7rem;
    border-radius: 16px;
    background: linear-gradient(120deg,#e8f3ee,#f5f7f3);
    border: 1px solid #d8e7df;
}
.hero h1 {
    color: #194c43;
}
.kicker {
    color: #477368;
    text-transform: uppercase;
    letter-spacing: .12em;
    font-size: .75rem;
    font-weight: 700;
}
.smallnote {
    color: #687780;
    font-size: .88rem;
}
div[data-testid="stMetric"] {
    background: #f6f8f6;
    border: 1px solid #e2e9e4;
    padding: 12px;
    border-radius: 12px;
}
.framework-box {
    background: #edf5f0;
    border: 1px solid #d6e6db;
    border-radius: 12px;
    padding: 18px;
    text-align: center;
    margin: 8px 0;
}
</style>
""", unsafe_allow_html=True)


# -------------------- LITERATURE DATABASE --------------------

papers = [
    {
        "year": 2024,
        "authors": "Ekramzadeh, Kalantar-Zadeh & Kopple",
        "title": "The Relevance of Phytate for the Treatment of Chronic Kidney Disease",
        "type": "Review",
        "food": "Plant foods broadly",
        "methods": "Literature review / CKD context",
        "outcomes": "Phytate binding of phosphate and minerals",
        "takeaway": "Phytate can bind phosphate and minerals. Its implications depend on dietary and clinical context. Proposed therapeutic benefits need further clinical evidence.",
        "doi": "10.2215/CJN.0000000000000558",
        "url": "https://pubmed.ncbi.nlm.nih.gov/39110986/"
    },
    {
        "year": 2020,
        "authors": "Rousseau et al.",
        "title": "Barriers Impairing Mineral Bioaccessibility and Bioavailability in Plant-Based Foods and the Perspectives for Food Processing",
        "type": "Review",
        "food": "Legumes and cereals",
        "methods": "Soaking, dehulling, fermentation, germination and heating",
        "outcomes": "Mineral bioaccessibility and bioavailability",
        "takeaway": "Processing may reduce antinutrients, but it can also cause mineral losses. Effects depend on food matrix and process conditions.",
        "doi": "10.1080/10408398.2018.1552243",
        "url": "https://pubmed.ncbi.nlm.nih.gov/30632768/"
    },
    {
        "year": 2022,
        "authors": "Zhang, Stockmann, Ng & Ajlouni",
        "title": "Revisiting Phytate-Element Interactions: Implications for Iron, Zinc and Calcium Bioavailability",
        "type": "Review",
        "food": "Legumes",
        "methods": "Phytate-mineral interactions",
        "outcomes": "Iron, zinc and calcium bioavailability",
        "takeaway": "Phytate-mineral molar ratios are imperfect predictors because other food-matrix factors also influence mineral bioavailability.",
        "doi": "10.1080/10408398.2020.1846014",
        "url": "https://pubmed.ncbi.nlm.nih.gov/33190514/"
    },
    {
        "year": 2022,
        "authors": "Elliott, Woods, Green & Nugent",
        "title": "Can Sprouting Reduce Phytate and Improve Nutrient Bioaccessibility in Cereals and Legumes?",
        "type": "Review",
        "food": "Cereals and legumes",
        "methods": "Sprouting and germination",
        "outcomes": "Phytate and mineral bioaccessibility",
        "takeaway": "Sprouting can activate phytase, but outcomes vary by species, cultivar and processing conditions. Human bioavailability evidence remains limited.",
        "doi": "10.1111/nbu.12549",
        "url": "https://pubmed.ncbi.nlm.nih.gov/36045098/"
    },
    {
        "year": 2024,
        "authors": "Nsabimana, Ismail & Lazarte",
        "title": "Enhancing Iron and Zinc Bioavailability in Maize through Phytate Reduction",
        "type": "Original study",
        "food": "Maize",
        "methods": "Fermentation, soaking and germination",
        "outcomes": "Phytate and estimated iron/zinc availability",
        "takeaway": "The combined processing treatment reduced phytate and improved estimated mineral availability in the studied maize samples.",
        "doi": "10.3389/fnut.2024.1478155",
        "url": "https://www.frontiersin.org/journals/nutrition/articles/10.3389/fnut.2024.1478155/full"
    },
    {
        "year": 2025,
        "authors": "Khare, Barhate, Wang & Arora",
        "title": "Modulating Antinutrients and Mineral Content in Seeds and Vegetables",
        "type": "Original study",
        "food": "Seeds and leafy vegetables",
        "methods": "Roasting, germination, blanching and sequential processing",
        "outcomes": "Antinutrients, iron and zinc bioaccessibility",
        "takeaway": "Reported outcomes were mineral-specific. Some treatments improved iron bioaccessibility, while zinc bioaccessibility decreased after processing.",
        "doi": "10.1016/j.fbp.2025.06.002",
        "url": "https://www.sciencedirect.com/science/article/abs/pii/S0960308525001166"
    },
    {
        "year": 2021,
        "authors": "Feizollahi et al.",
        "title": "Review of the Beneficial and Anti-Nutritional Qualities of Phytic Acid",
        "type": "Review",
        "food": "Cereals and legumes",
        "methods": "Soaking, germination and dephytinization methods",
        "outcomes": "Phytate reduction and food functionality",
        "takeaway": "Phytate has both nutritional and antinutritional dimensions. Processing methods differ in their effectiveness and implications.",
        "doi": "10.1016/j.foodres.2021.110284",
        "url": "https://www.sciencedirect.com/science/article/pii/S0963996921001836"
    }
]


# -------------------- HEADER --------------------

st.markdown("""
<div class="hero">
    <div class="kicker">Food Science × Applied Nutrition</div>
    <h1>🌱 PlantNutri Evidence Explorer</h1>
    <div>Processing, phytate and mineral bioaccessibility in plant-based foods</div>
    <p class="smallnote">
    A literature-based research concept by Aqsa Kanwal.
    No laboratory experiments or original experimental results are represented.
    </p>
</div>
""", unsafe_allow_html=True)

st.write("")


# -------------------- NAVIGATION --------------------

tab1, tab2, tab3, tab4, tab5, tab6, tab7 = st.tabs([
    "Overview",
    "Research Framework",
    "Evidence Library",
    "Processing Insights",
    "Research Questions",
    "Scenario Tool",
    "Evidence Quality & Methodology"
])


# =====================================================
# TAB 1: OVERVIEW
# =====================================================

with tab1:

    st.subheader("Research focus")

    st.write(
        "How does published food-science evidence explain the relationship "
        "between processing, phytate and the potential bioaccessibility "
        "of iron and zinc in plant-based foods?"
    )

    c1, c2, c3 = st.columns(3)

    c1.metric("Selected sources", len(papers))
    c2.metric("Publication window", "2020–2025")
    c3.metric("Research type", "Secondary")

    st.markdown("#### Why this question matters")

    st.write(
        "Total mineral content is not the same as the amount released during "
        "digestion. Phytate and other food-matrix components can influence "
        "mineral solubility, while processing can both reduce antinutrients "
        "and cause mineral losses."
    )

    st.info(
        "Phytate reduction alone is not proof of improved human mineral "
        "absorption. In-vitro bioaccessibility, estimated molar ratios "
        "and human bioavailability are different outcomes."
    )

    st.markdown("#### Project objectives")

    st.write("""
    1. Examine published evidence on processing and phytate reduction.
    2. Compare reported iron and zinc outcomes.
    3. Identify food-matrix and methodological differences.
    4. Distinguish mineral content from bioaccessibility and bioavailability.
    5. Identify questions for future primary research.
    """)

    st.markdown("#### Project design")

    st.write(
        "This is a proposed rapid evidence map. A documented database search, "
        "screening log and structured data-extraction process are planned "
        "as the next research steps."
    )


# =====================================================
# TAB 2: RESEARCH FRAMEWORK
# =====================================================

with tab2:

    st.subheader("Conceptual Research Framework")

    st.write(
        "The framework illustrates the proposed relationship between "
        "plant-based food matrices, processing conditions, phytate "
        "and mineral bioaccessibility."
    )

    st.markdown("""
    <div class="framework-box">
        <h3>🌾 Plant-Based Food Matrices</h3>
        Cereals · Legumes · Seeds · Vegetables
    </div>
    <div style="text-align:center;font-size:25px;color:#477368;">↓</div>
    <div class="framework-box">
        <h3>⚙️ Food Processing</h3>
        Soaking · Germination · Fermentation · Thermal processing
    </div>
    <div style="text-align:center;font-size:25px;color:#477368;">↓</div>
    <div class="framework-box">
        <h3>🧪 Phytate and Mineral Changes</h3>
        Phytate concentration · Mineral retention · Food matrix changes
    </div>
    <div style="text-align:center;font-size:25px;color:#477368;">↓</div>
    <div class="framework-box">
        <h3>🔬 Mineral Bioaccessibility</h3>
        Iron and zinc evaluated separately
    </div>
    <div style="text-align:center;font-size:25px;color:#477368;">↓</div>
    <div class="framework-box">
        <h3>📚 Evidence Interpretation</h3>
        Methodological comparison · Limitations · Research directions
    </div>
    """, unsafe_allow_html=True)

    st.markdown("### Variables considered")

    variables = pd.DataFrame([
        ["Food matrix", "Food type, cultivar, seed structure"],
        ["Processing", "Time, temperature, pH, moisture"],
        ["Phytate", "Initial and post-processing concentration"],
        ["Minerals", "Iron and zinc content and retention"],
        ["Measurement", "Assay methods and digestion protocols"],
        ["Outcomes", "Bioaccessibility or bioavailability"]
    ], columns=["Research component", "Variables"])

    st.dataframe(
        variables,
        use_container_width=True,
        hide_index=True
    )

    st.info(
        "This is a conceptual framework for organising published evidence. "
        "It does not represent an experimentally validated causal model."
    )


# =====================================================
# TAB 3: EVIDENCE LIBRARY
# =====================================================

with tab3:

    st.subheader("Search and filter the literature")

    f1, f2 = st.columns(2)

    with f1:
        types = st.multiselect(
            "Evidence type",
            sorted({p["type"] for p in papers}),
            default=sorted({p["type"] for p in papers})
        )

    with f2:
        foods = st.multiselect(
            "Food group",
            sorted({p["food"] for p in papers}),
            default=sorted({p["food"] for p in papers})
        )

    query = st.text_input(
        "Search title, author, method or outcome"
    )

    filtered = []

    for p in papers:

        searchable = " ".join(
            str(v) for v in p.values()
        ).lower()

        if (
            p["type"] in types
            and p["food"] in foods
            and query.lower() in searchable
        ):
            filtered.append(p)

    st.caption(
        f"Showing {len(filtered)} of {len(papers)} selected sources"
    )

    for p in filtered:

        with st.expander(
            f'{p["year"]} · {p["title"]}'
        ):

            st.write(f'**Authors:** {p["authors"]}')
            st.write(f'**Type:** {p["type"]} | **Food:** {p["food"]}')
            st.write(f'**Methods / focus:** {p["methods"]}')
            st.write(f'**Outcome:** {p["outcomes"]}')
            st.write(p["takeaway"])

            st.markdown(
                f'[Open publication]({p["url"]}) · DOI: `{p["doi"]}`'
            )

    st.caption(
        "These are preliminary literature records. Verify complete "
        "bibliographic details and findings against original publications."
    )


# =====================================================
# TAB 4: PROCESSING INSIGHTS
# =====================================================

with tab4:

    st.subheader("What the selected literature suggests")

    st.write(
        "Qualitative comparison of processing methods. "
        "This is not a pooled statistical analysis."
    )

    rows = [
        [
            "Soaking",
            "May leach soluble phytate and other compounds.",
            "Minerals can also leach into discarded water.",
            "Compare phytate reduction and mineral retention."
        ],
        [
            "Germination / sprouting",
            "Activates endogenous phytase in many grains and legumes.",
            "Effects depend on species, cultivar, time, temperature and moisture.",
            "Do not generalize from one crop to all plant foods."
        ],
        [
            "Fermentation",
            "Microbial and endogenous phytase activity can reduce phytate.",
            "Starter culture, pH, duration and substrate matter.",
            "Report process conditions and mineral-specific outcomes."
        ],
        [
            "Thermal processing",
            "Can alter antinutrients and food-matrix structure.",
            "Mineral losses or changes in bioaccessibility may occur.",
            "Separate total mineral content from bioaccessibility."
        ]
    ]

    df = pd.DataFrame(
        rows,
        columns=[
            "Processing",
            "Potential effect",
            "Important caution",
            "Research implication"
        ]
    )

    st.dataframe(
        df,
        use_container_width=True,
        hide_index=True
    )

    st.markdown("### A key research consideration")

    st.write(
        "Iron and zinc should be evaluated separately. Changes in phytate "
        "or one mineral outcome do not automatically establish the same "
        "response for another mineral."
    )

    st.info(
        "The processing table summarises general scientific considerations. "
        "It should not be interpreted as a quantitative result from one study."
    )


# =====================================================
# TAB 5: RESEARCH QUESTIONS
# =====================================================

with tab5:

    st.subheader("Questions arising from the literature")

    questions = [
        (
            "Q1 · Food matrix",
            "How much do food type, cultivar and seed structure explain "
            "differences in processing outcomes?"
        ),
        (
            "Q2 · Mineral-specific effects",
            "Why can a processing treatment improve iron bioaccessibility "
            "but not zinc bioaccessibility?"
        ),
        (
            "Q3 · Measurement",
            "How do phytate assays, dry/wet-weight reporting and digestion "
            "models affect comparisons between studies?"
        ),
        (
            "Q4 · Translation",
            "What evidence is available beyond in-vitro bioaccessibility, "
            "and when can findings be translated to human nutrition?"
        ),
        (
            "Q5 · Practical relevance",
            "Which food-process combinations merit further primary research "
            "in commonly consumed plant foods?"
        )
    ]

    for title, question in questions:

        st.markdown(f"**{title}**")
        st.write(question)

    st.info(
        "These are proposed research questions derived from preliminary "
        "literature exploration. They are not claims that no prior study "
        "has addressed them."
    )


# =====================================================
# TAB 6: SCENARIO TOOL
# =====================================================

with tab6:

    st.subheader("User-entered scenario calculator")

    st.write(
        "Enter values from a paper or dataset you are analysing. "
        "The calculator determines percentage change only."
    )

    a, b = st.columns(2)

    with a:
        baseline = st.number_input(
            "Baseline value",
            min_value=0.0,
            value=10.0,
            step=0.1
        )

    with b:
        processed = st.number_input(
            "Processed value",
            min_value=0.0,
            value=7.0,
            step=0.1
        )

    if baseline > 0:

        change = (
            (processed - baseline) / baseline
        ) * 100

        st.metric(
            "Percentage change",
            f"{change:+.1f}%"
        )

        if change < 0:
            st.write("The entered processed value is lower than baseline.")
        elif change > 0:
            st.write("The entered processed value is higher than baseline.")
        else:
            st.write("The entered values are equal.")

        st.caption(
            "Formula: (processed − baseline) ÷ baseline × 100."
        )

    else:

        st.warning(
            "Baseline must be greater than zero."
        )

    st.info(
        "Default numbers are demonstration inputs only. "
        "The calculator does not predict biological absorption."
    )


# =====================================================
# TAB 7: EVIDENCE QUALITY & METHODOLOGY
# =====================================================

with tab7:

    st.subheader("Evidence Quality & Research Limitations")

    st.write(
        "A critical appraisal framework for interpreting published "
        "research on phytate, processing and mineral bioaccessibility."
    )

    st.markdown("### 1. Types of evidence")

    evidence_types = [
        (
            "Review articles",
            "Summarise findings across multiple publications.",
            "Conclusions depend on the quality and coverage of included studies."
        ),
        (
            "Original food studies",
            "Provide experimental observations for specific food matrices.",
            "Results may not generalise to other crops or processing conditions."
        ),
        (
            "In-vitro digestion studies",
            "Estimate nutrient release during simulated digestion.",
            "Do not independently establish absorption in humans."
        ),
        (
            "Human studies",
            "Can provide evidence about absorption and physiological outcomes.",
            "Results depend on study design, participants and dietary context."
        )
    ]

    for title, strength, limitation in evidence_types:

        with st.expander(title):

            st.write("**Strength:** " + strength)
            st.write("**Limitation:** " + limitation)

    st.markdown("### 2. Important sources of variation")

    limitations = pd.DataFrame([
        ["Food variety", "Cultivar, seed structure and maturity"],
        ["Processing conditions", "Time, temperature, pH and moisture"],
        ["Analytical methods", "Different phytate and mineral assays"],
        ["Reporting basis", "Dry weight versus wet weight"],
        ["Digestion models", "Different in-vitro protocols"],
        ["Outcome definition", "Mineral content, bioaccessibility or bioavailability"]
    ], columns=["Factor", "Why it matters"])

    st.dataframe(
        limitations,
        use_container_width=True,
        hide_index=True
    )

    st.markdown("### 3. Proposed research methodology")

    methodology = [
        ("Stage 1 · Literature search",
         "Search relevant scientific databases using phytate, iron, zinc, "
         "bioaccessibility and food-processing keywords."),
        ("Stage 2 · Screening",
         "Screen titles, abstracts and full texts against documented inclusion "
         "and exclusion criteria."),
        ("Stage 3 · Data extraction",
         "Record food matrix, processing conditions, phytate measurements, "
         "mineral outcomes and analytical methods."),
        ("Stage 4 · Evidence comparison",
         "Compare findings by food group, processing method and mineral."),
        ("Stage 5 · Critical synthesis",
         "Identify methodological differences, limitations and questions "
         "for future research.")
    ]

    for stage, description in methodology:

        st.markdown(f"**{stage}**")
        st.write(description)

    st.warning(
        "This is a proposed methodology, not a completed systematic review. "
        "Database searches, screening and extraction have not yet been "
        "documented as completed activities."
    )

    st.markdown("### 4. Critical interpretation")

    st.info(
        "A reduction in phytate does not automatically mean that iron or zinc "
        "absorption will improve. Mineral retention, food composition, "
        "processing conditions and digestion methods must also be considered."
    )

    st.markdown("### 5. Future research directions")

    st.write("""
    - Compare processing methods within the same food matrix.
    - Report iron and zinc outcomes separately.
    - Record phytate reduction alongside mineral retention.
    - Distinguish in-vitro bioaccessibility from human bioavailability.
    - Improve comparability through standardised analytical methods.
    """)

    st.caption(
        "This framework is not a formal risk-of-bias assessment or "
        "a validated quality score for the selected papers."
    )


# =====================================================
# KEY DEFINITIONS
# =====================================================

st.divider()

st.subheader("Key definitions")

with st.expander("Phytate"):

    st.write(
        "A phosphorus-storage compound in many seeds, cereals and legumes. "
        "It can bind minerals and influence their solubility during digestion."
    )

with st.expander("Mineral content"):

    st.write(
        "The total amount of a mineral measured in a food sample. "
        "It does not tell us how much becomes available during digestion."
    )

with st.expander("Bioaccessibility"):

    st.write(
        "The fraction of a nutrient released from the food matrix during "
        "digestion and potentially available for absorption. In-vitro models "
        "estimate this process under laboratory conditions."
    )

with st.expander("Bioavailability"):

    st.write(
        "The proportion of a nutrient that is absorbed and becomes available "
        "for physiological use. Human bioavailability cannot be established "
        "from a food photograph or a simple composition table."
    )


# -------------------- FOOTER --------------------

st.divider()

st.caption(
    "PlantNutri Evidence Explorer | Food Science × Applied Nutrition | "
    "Academic discussion prototype by Aqsa Kanwal"
)

st.caption(
    "Preliminary evidence summaries. Verify bibliographic details and "
    "study-specific findings against original full-text publications."
)
