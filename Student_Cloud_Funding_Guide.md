# Student Guide: Accessing Free Cloud Infrastructure (₹0 Budget)

This guide outlines how to secure the necessary cloud credits to run the 100,000 simulations and ML training for the ChromAL project without spending your own money.

---

## 1. GitHub Student Developer Pack (Priority #1)
This is the most valuable resource for student teams. It provides a massive bundle of free tools.

*   **Key Benefit:** **$200 in DigitalOcean credits** (Valid for 1 year).
*   **Use Case:** Use these credits to spin up a 20-node Dask cluster to run all 100k pyCalphad simulations in under 1 hour.
*   **How to Apply:**
    1.  Go to [education.github.com/pack](https://education.github.com/pack).
    2.  Click "Get the pack."
    3.  **Requirements:** You must use your school-issued email address (`.edu` or equivalent like `.ac.in`).
    4.  **Verification:** You will need to upload a photo of your Student ID card or a current semester fee receipt.
    5.  **Approval Time:** Usually 2–5 days.

---

## 2. Google Cloud for Students (GCP)
*   **Key Benefit:** **$300 in credits** + Free Tier usage.
*   **Use Case:** High-memory instances for GPR model training or using Google Kubernetes Engine (GKE) for scaling.
*   **How to Apply:**
    1.  Visit [cloud.google.com/edu/students](https://cloud.google.com/edu/students).
    2.  Register with your student email.
    3.  **Pro Tip:** Do not use these credits for small tasks. Save them for the "Big Training Run" in Q2.

---

## 3. AWS Activate for Students
*   **Key Benefit:** **$1,000 – $5,000 in credits** (if eligible via an incubator) or smaller amounts via AWS Educate.
*   **Use Case:** Accessing A100/H100 GPUs which are expensive but necessary for very large Gaussian Process models.
*   **How to Apply:**
    1.  Check if your university is an [AWS Educate](https://aws.amazon.com/education/awseducate/) member.
    2.  If you are part of a college startup cell, ask them for an "Activate Org ID." This unlocks the $1,000+ credit tier.

---

## 4. Azure for Students
*   **Key Benefit:** **$100 in credits** (No credit card required).
*   **Use Case:** Good for hosting the Streamlit Digital Twin (Phase 4) or small SQL databases for your RAG data.
*   **How to Apply:**
    1.  Go to [azure.microsoft.com/free/students/](https://azure.microsoft.com/free/students/).
    2.  Sign in with your university account.

---

## 5. Free "Permanent" Resources (No Application Needed)
If you don't want to wait for approvals, use these immediately:

| Platform | Best For | Free Limit |
| :--- | :--- | :--- |
| **Kaggle** | GPU Training | 30 hours/week of NVIDIA T4/P100 GPUs. |
| **Google Colab** | Prototyping | ~12-hour sessions with limited GPU/TPU access. |
| **Oracle Cloud** | Databases/Hosting | "Always Free" tier includes 4 ARM Ampere A1 Compute instances (24GB RAM). |

---

## Action Plan for the Team (Next 48 Hours)
1.  **Student 1:** Apply for the **GitHub Student Pack** (Target: DigitalOcean credits).
2.  **Student 2:** Apply for **Azure for Students** (Quickest approval, use for testing).
3.  **Student 3:** Sign up for **Kaggle** and verify phone number (Immediate access to GPUs).

**Important Note:** When using these credits, **ALWAYS** set up "Budget Alerts" to notify you if you are spending credits faster than expected. Use "Spot Instances" (DigitalOcean calls them "Droplets") to make your credits last 5x longer.
