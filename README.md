# 🌱 PlantNutri Evidence Explorer

### Exploring Food Processing, Phytate, and Mineral Bioaccessibility in Plant-Based Foods

<p align="center">
  <a href="https://plantnutri-evidence-explorer-rrw4tvkcktbchsh6g9ewnn.streamlit.app/">
    <strong>🚀 Launch Live Dashboard</strong>
  </a>
  &nbsp; | &nbsp;
  <a href="https://github.com/aqsaakanwal/PlantNutri-Evidence-Explorer">
    <strong>💻 GitHub Repository</strong>
  </a>
</p>

---

## 📌 Project Overview

**PlantNutri Evidence Explorer** is a literature-based research project and interactive evidence dashboard focused on understanding how food-processing methods influence phytate levels and the potential bioaccessibility of essential minerals, particularly iron and zinc, in plant-based foods.

Plant-based foods are important sources of nutrients; however, their nutritional value can be influenced by naturally occurring antinutritional compounds such as **phytate (phytic acid)**. Phytate can bind minerals and potentially reduce their accessibility during digestion.

This project brings together selected published research and an interactive dashboard to explore the relationship between:

- Plant-based food matrices
- Food-processing techniques
- Phytate and mineral interactions
- Iron and zinc bioaccessibility
- Evidence interpretation and research gaps

The project aims to support a clearer understanding of food-processing evidence and its implications for plant-based nutrition.

## 🎯 Research Focus

**Central Research Question:**

*How does food-processing evidence help explain changes in phytate and the potential bioaccessibility of iron and zinc in plant-based foods?*

### Research Objectives

1. Explore the role of phytate in mineral interactions within plant-based foods.
2. Examine how processing methods may influence phytate levels.
3. Understand the relationship between phytate reduction and mineral bioaccessibility.
4. Compare findings and limitations across selected published studies.
5. Identify methodological gaps and opportunities for future research.

## 🧪 Interactive Dashboard Features

The Streamlit dashboard is organized into seven sections:

| Section | Description |
|---|---|
| **Overview** | Introduces the research focus, objectives, and project design. |
| **Research Framework** | Presents the conceptual relationship between food matrices, processing, phytate, and mineral bioaccessibility. |
| **Evidence Library** | Provides a searchable collection of selected research records. |
| **Processing Insights** | Explores soaking, germination, fermentation, and thermal processing. |
| **Research Questions** | Outlines proposed research questions and directions. |
| **Scenario Tool** | Allows users to calculate percentage changes using their own input values. |
| **Evidence Quality & Methodology** | Discusses evidence strengths, limitations, and the proposed literature-based methodology. |

## 🔬 Conceptual Research Framework

The project follows this conceptual pathway:

**Plant-Based Food Matrices**  
↓  
**Food Processing Interventions**  
↓  
**Changes in Phytate and Mineral Interactions**  
↓  
**Potential Mineral Bioaccessibility**  
↓  
**Critical Evidence Interpretation**

This framework is intended to organize and interpret published evidence rather than establish a validated causal or predictive model.

## ⚙️ Processing Methods Explored

The dashboard considers four major processing approaches:

- **Soaking:** Examines its potential role in reducing phytate under different conditions.
- **Germination:** Explores biochemical changes associated with seed sprouting.
- **Fermentation:** Considers microbial activity and its potential influence on phytate degradation.
- **Thermal Processing:** Explores the effects of heat treatment on food composition and mineral-related properties.

Processing outcomes may vary depending on food type, processing conditions, analytical methods, and study design.

## 📊 Scenario Calculator

The dashboard includes an interactive percentage-change calculator.

Users can enter baseline and processed values to calculate the relative change:

\[
\text{Percentage Change} =
\frac{\text{Processed Value} - \text{Baseline Value}}
{\text{Baseline Value}} \times 100
\]

This tool is intended for educational and exploratory calculations. It does not predict mineral absorption, human bioavailability, or clinical outcomes.

## 📚 Research Approach

This project is designed as a **proposed non-experimental, literature-based evidence exploration**.

The planned approach includes:

1. Defining the research scope and eligibility criteria.
2. Searching relevant scientific literature.
3. Screening studies according to predefined criteria.
4. Extracting information on food matrices, processing conditions, phytate, and mineral-related outcomes.
5. Comparing findings while considering methodological differences and evidence limitations.

The current dashboard contains selected preliminary literature records. It should not be interpreted as a completed systematic review or comprehensive evidence map.

## ⚠️ Scientific Considerations and Limitations

A key distinction in this project is the difference between:

- **Mineral content:** The total amount of a mineral present in a food.
- **Mineral bioaccessibility:** The fraction potentially released from the food matrix and available for absorption during digestion.
- **Mineral bioavailability:** The extent to which a nutrient is absorbed and utilized by the human body.

A reduction in phytate does not automatically demonstrate improved human mineral absorption.

Likewise, in-vitro bioaccessibility findings cannot independently establish human bioavailability.

The dashboard is an evidence exploration tool, not a clinical nutrition tool or validated predictive model.

## 🛠️ Technology Stack

- **Python** — Core programming language
- **Streamlit** — Interactive web application
- **Pandas** — Data handling and organization
- **GitHub** — Version control and project hosting
- **Streamlit Community Cloud** — Application deployment

## 🚀 Run Locally

### 1. Clone the repository

```bash
git clone https://github.com/aqsaakanwal/PlantNutri-Evidence-Explorer.git
```

### 2. Navigate to the project directory

```bash
cd PlantNutri-Evidence-Explorer
```

### 3. Create a virtual environment (recommended)

```bash
python -m venv .venv
```

Activate it on Windows:

```powershell
.venv\Scripts\activate
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Launch the dashboard

```bash
streamlit run app.py
```

The application will be available locally at:

`http://localhost:8501`

## 📁 Repository Structure

```text
PlantNutri-Evidence-Explorer/
│
├── app.py
├── requirements.txt
├── README.md
└── PlantNutri_Research_Concept.docx  (optional)
```

## 🔭 Future Directions

Potential future development includes:

- Expanding the literature database through a documented search and screening process.
- Verifying all references and extracting study-specific findings from full texts.
- Adding structured evidence-extraction fields.
- Comparing processing conditions across different plant-based food matrices.
- Improving evidence-quality assessment.
- Identifying research gaps in phytate reduction and mineral bioaccessibility.

## 👩
