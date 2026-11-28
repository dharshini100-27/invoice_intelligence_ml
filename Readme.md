# Vendor Invoice Intelligence System
**Freight Cost Prediction & Invoice Risk Flagging**

## 📌 Table of Contents
- <a href="#project-overview">Project Overview</a>
- <a href="#business-objectives">Business Objectives</a>
- <a href="#data-sources">Data Sources</a>
- <a href="#eda">Exploratory Data Analysis</a>
- <a href="#models-used">Models Used</a>
- <a href="#metrics">Evaluation Metrics</a>
- <a href="#application">Application</a>
- <a href="#project-structure">Project Structure</a>
- <a href="#how-to-run-this-project">How to Run This Project</a>
- <a href="#author--contact">Author & Contact</a>
---

<h2><a class="anchor" id="project-overview"></a>📌 Project Overview</h2>

## Application Preview

![Dashboard Overview](images/dashboard.png)

This project implements an **end-to-end machine learning system** designed to support finance teams by:

1. **Predicting expected freight cost** for vendor invoices.
2. **Flagging high-risk invoices** that require manual review due to abnormal cost, freight, or operational patterns.

---

<h2><a class="anchor" id="business-objectives"></a>🎯 Business Objectives</h2>

- **Improve Freight Cost Forecasting:** Accurately estimate expected shipping and freight charges based on invoice quantity and dollar volume.
- **Automate Invoice Risk Detection:** Identify billing discrepancies (such as invoice dollar vs. purchase order item dollar mismatches) and delivery delays requiring manual approval.
- **Reduce Financial Leakage & Manual Workload:** Streamline finance operations by auto-approving low-risk invoices and prioritizing anomalies for audit.

---

<h2><a class="anchor" id="data-sources"></a>🗄️ Data Sources</h2>

The data is stored in a SQLite relational database (`data/inventory.db`) containing vendor procurement and billing records:

- **`vendor_invoice`:** Vendor invoice details including `PONumber`, `Quantity`, `Dollars`, `Freight`, `PODate`, `InvoiceDate`, and `PayDate`.
- **`purchases`:** Line-item purchase order records including `PONumber`, `Brand`, `Quantity`, `Dollars`, `PODate`, and `ReceivingDate`.
- **`purchase_prices` & `inventory`:** Supporting product pricing and inventory reference tables.

---

<h2><a class="anchor" id="eda"></a>📊 Exploratory Data Analysis</h2>

- **SQL Feature Aggregation:** Joined `vendor_invoice` with aggregated `purchases` metrics (`total_brands`, `total_item_quantity`, `total_item_dollars`, `avg_receiving_delay`) and computed date intervals (`days_po_to_invoice`, `days_to_pay`).
- **Risk Label Engineering (`flag_invoice`):** Invoices are flagged (`1`) for manual approval if `|invoice_dollars - total_item_dollars| > 5` or `avg_receiving_delay > 10` days; otherwise marked safe (`0`).
- **Feature Selection & Scaling:** Selected core numerical predictors (`invoice_quantity`, `invoice_dollars`, `Freight`, `total_item_quantity`, `total_item_dollars`) and standardized features with `StandardScaler`.

---

<h2><a class="anchor" id="models-used"></a>🤖 Models Used</h2>

1. **Freight Cost Prediction (Regression):**
   - Trained a regression model (`models/predict_freight_model.pkl`) to estimate `Freight` cost from invoice `Quantity` and `Dollars`.
2. **Invoice Manual Approval Flagging (Classification):**
   - Trained a tuned **Random Forest Classifier** (`models/predict_flag_invoice.pkl`) using cross-validated hyperparameter search (`n_estimators`, `max_depth`, `min_samples_split`, `min_samples_leaf`, `criterion`) optimized for F1-score.

---

<h2><a class="anchor" id="metrics"></a>📈 Evaluation Metrics</h2>

- **Regression (Freight Prediction):** Evaluated using Mean Absolute Error (MAE), Root Mean Squared Error (RMSE), and $R^2$ score.
- **Classification (Invoice Risk Flagging):** Evaluated using **Accuracy**, **F1-Score**, **Precision**, **Recall**, and **Confusion Matrix** on a held-out 20% test split (`random_state=42`).

---

<h2><a class="anchor" id="application"></a>🖥️ Application</h2>

An interactive **Streamlit** web portal (`app.py`) provides two production inference modules:

- **🚚 Freight Cost Prediction:** Enter invoice quantity and invoice dollars to calculate estimated freight cost in real time.
- **🚨 Invoice Manual Approval Flag:** Enter invoice quantity, freight cost, invoice dollars, total item quantity, and total item dollars to determine whether an invoice is safe for auto-approval or requires manual review.

---

<h2><a class="anchor" id="project-structure"></a>📁 Project Structure</h2>

```text
Machine Learning Project/
├── data/
│   └── inventory.db
├── freight_cost_prediction/
│   ├── data_preprocessing.py
│   ├── modeling_evaluation.py
│   └── train.py
├── invoice_flagging/
│   ├── data_preprocessing.py
│   ├── modeling_evaluation.py
│   └── train.py
├── inference/
│   ├── predict_freight.py
│   └── predict_invoice_flag.py
├── models/
│   ├── predict_freight_model.pkl
│   ├── predict_flag_invoice.pkl
│   └── scaler.pkl
├── app.py
└── README.md
```

---

<h2><a class="anchor" id="how-to-run-this-project"></a>🚀 How to Run This Project</h2>

1. **Install Dependencies:**
   ```bash
   pip install pandas numpy scikit-learn joblib streamlit plotly
   ```

2. **Train the Models:**
   ```bash
   python freight_cost_prediction/train.py
   python invoice_flagging/train.py
   ```

3. **Launch the Streamlit Application:**
   ```bash
   streamlit run app.py
   ```

---

<h2><a class="anchor" id="author--contact"></a>👤 Author & Contact</h2>

- **Project:** Vendor Invoice Intelligence System (End-to-End ML Pipeline & Deployment)
- **Tech Stack:** Python, SQLite, SQL, Scikit-Learn, Joblib, Streamlit
