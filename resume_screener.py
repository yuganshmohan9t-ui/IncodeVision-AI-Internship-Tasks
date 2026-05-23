# ============================================================
#  AI-DRIVEN RESUME SCREENING SYSTEM — IncodevVision Task 2
#  Author   : Yugansh Mohan | #  Method   : TF-IDF Vectorisation + Cosine Similarity
#  Platform : Python 3.8+ | Requires: scikit-learn
# ============================================================
#  INSTALL DEPENDENCY (if not already installed):
#    pip install scikit-learn
# ============================================================

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
import math

# ─────────────────────────────────────────────────────────────
#  JOB DESCRIPTION  (Finance Operations & QA Intern)
# ─────────────────────────────────────────────────────────────

JOB_DESCRIPTION = """
We are seeking a Finance Operations and Quality Assurance Intern to join our
FinTech division. The ideal candidate will have a strong foundation in financial
analysis, data reconciliation, and process quality assurance. Proficiency in
Microsoft Excel, financial modelling, and basic SQL is required. Knowledge of
accounting principles, financial reporting, variance analysis, and accounts
payable/receivable workflows is essential. Familiarity with ERP systems such as
SAP or Oracle is a plus. The candidate should demonstrate analytical thinking,
attention to detail, and the ability to work with cross-functional teams.
Experience with Python or data visualisation tools (Power BI, Tableau) will be
an added advantage. Strong communication skills, both written and verbal, are
expected. Prior internship or project experience in banking, NBFC, or FinTech
is preferred. Knowledge of regulatory compliance, SEBI guidelines, and financial
risk management will be considered a positive differentiator.
"""

# ─────────────────────────────────────────────────────────────
#  CANDIDATE RESUME CORPUS
# ─────────────────────────────────────────────────────────────

RESUMES = {
    "Anika Sharma": """
    BBA Finance student at Symbiosis International University. Completed a 2-month
    internship at ICICI Bank in the Finance Operations department, assisting with
    accounts payable, reconciliation, and daily MIS reporting. Proficient in Microsoft
    Excel including pivot tables, VLOOKUP, and financial modelling. Familiar with SAP
    ERP for transaction processing and variance analysis. Completed courses in financial
    reporting and SEBI regulatory compliance. Strong analytical skills with attention
    to detail. Experience in preparing balance sheets and income statements. Participated
    in a Quality Assurance project to audit transaction workflows. Excellent written
    and verbal communication skills. Finance, accounting, financial analysis, data
    reconciliation, ERP systems, banking, risk management.
    """,

    "Rohan Mehta": """
    B.Tech Computer Science student at VIT Vellore with a specialisation in Data
    Science. Skilled in Python, machine learning, deep learning, TensorFlow, and
    PyTorch. Experience with data pipelines, REST APIs, web scraping, and backend
    development using Django and Flask. Worked on two open-source NLP projects.
    Familiar with cloud platforms (AWS, GCP). Strong programming and algorithm
    design skills. Limited exposure to finance domain but completed one online
    course in financial markets. Participated in a hackathon on AI-powered fraud
    detection. Knowledge of SQL, MongoDB, and data visualisation using Matplotlib.
    """,

    "Priya Nair": """
    MBA Finance and Analytics from IIM Kozhikode. Two years of work experience as a
    Financial Analyst at Deloitte India covering financial modelling, variance analysis,
    accounts payable/receivable management, and P&L reporting. Proficient in Excel,
    Power BI, Tableau, and SQL for financial data analysis and visualisation. Worked
    extensively with SAP and Oracle ERP systems in a finance operations environment.
    Deep understanding of SEBI guidelines, financial risk management, and regulatory
    compliance. Excellent communication and cross-functional team collaboration skills.
    Experience in internal audit, quality assurance of financial processes, and
    reconciliation of large datasets. Certified in CFA Level 1.
    """,

    "Kabir Singh": """
    BCA student at Amity University. Basic knowledge of C, Java, and HTML/CSS.
    Interest in mobile app development and UI/UX design. Completed a graphic design
    course and a digital marketing certification. Familiar with social media management
    and SEO techniques. Limited knowledge of finance or accounting. Participated in
    a college cultural fest as event coordinator. Hobbies include photography and
    video editing. No prior internship experience in finance or technology fields.
    Basic Microsoft Word and PowerPoint skills. Interested in entrepreneurship and
    startup culture.
    """,

    "Divya Krishnamurthy": """
    BBA FinTech student at Christ University Bangalore. Completed internship at a
    NBFC in the credit risk and financial operations team, working on loan disbursement
    reconciliation, Excel-based financial models, and MIS dashboards in Power BI.
    Strong understanding of accounting principles, financial reporting, and SEBI
    regulatory framework. Familiar with Python for data analysis (Pandas, NumPy,
    Matplotlib). Worked on a Quality Assurance project auditing financial transaction
    workflows and identifying process gaps. Excellent verbal and written communication.
    Knowledge of variance analysis, accounts payable, and cross-functional team
    collaboration. Participated in CFA Institute Research Challenge and NSE certified
    in financial markets.
    """,

    "Amit Verma": """
    B.Com Hons student at Delhi University. Proficient in financial accounting,
    cost accounting, and taxation. Good knowledge of Excel for financial calculations
    and basic modelling. Completed a summer internship at a chartered accountancy firm
    handling GST filing, TDS returns, and financial statement preparation. Familiar
    with Tally ERP for bookkeeping. Understanding of auditing principles and accounting
    standards (IndAS, IFRS basics). Written communication skills are strong. Limited
    exposure to data visualisation or advanced analytics tools. Completed online
    courses on financial risk management. Basic knowledge of banking operations and
    accounts reconciliation.
    """,
}

# ─────────────────────────────────────────────────────────────
#  CORE SCREENING ENGINE
# ─────────────────────────────────────────────────────────────

def build_tfidf_matrix(job_desc, resumes):
    """
    Build a TF-IDF vocabulary matrix from the JD and all resumes,
    then compute cosine similarity for each resume against the JD.
    Returns a ranked list of (candidate_name, score_percent) tuples.
    """
    corpus = [job_desc] + list(resumes.values())

    # TF-IDF Vectoriser — removes English stop words, uses sublinear tf scaling
    vectoriser = TfidfVectorizer(
        stop_words='english',
        sublinear_tf=True,      # Replace tf with 1 + log(tf)
        ngram_range=(1, 2),     # Unigrams + Bigrams for richer feature space
        min_df=1,
        max_df=0.95
    )

    tfidf_matrix = vectoriser.fit_transform(corpus)

    # JD vector = index 0; resume vectors = index 1..N
    jd_vector   = tfidf_matrix[0]
    res_vectors = tfidf_matrix[1:]

    # Cosine similarity: cos(θ) = (A·B) / (||A|| × ||B||)
    similarities = cosine_similarity(jd_vector, res_vectors).flatten()

    # Package results
    results = []
    for i, (name, _) in enumerate(resumes.items()):
        score_pct = round(float(similarities[i]) * 100, 2)
        results.append((name, score_pct))

    # Sort descending by match score
    results.sort(key=lambda x: x[1], reverse=True)
    return results, vectoriser


def get_rank_label(score):
    """Return a tier label based on percentage match."""
    if score >= 70:
        return "★★★  STRONG MATCH"
    elif score >= 45:
        return "★★☆  MODERATE MATCH"
    elif score >= 20:
        return "★☆☆  WEAK MATCH"
    else:
        return "☆☆☆  POOR MATCH"


def print_divider(char='─', width=72):
    print(char * width)


def print_header():
    print_divider('═')
    print("  AI-DRIVEN RESUME SCREENING SYSTEM")
    print("  IncodevVision AI Internship  |  Yugansh Mohan")
    print("  BBA FinTech — Christ University, Bangalore")
    print("  Method: TF-IDF Vectorisation + Cosine Similarity")
    print_divider('═')


def print_results(ranked_results, vectoriser, resumes, job_desc):
    total = len(ranked_results)

    print(f"\n  TARGET ROLE  : Finance Operations & QA Intern")
    print(f"  CANDIDATES   : {total} resumes processed")
    print(f"  VOCABULARY   : {len(vectoriser.vocabulary_)} unique TF-IDF features")
    print_divider()

    print(f"\n  {'RANK':<6} {'CANDIDATE NAME':<28} {'MATCH SCORE':>12}  {'TIER'}")
    print_divider('─')

    for rank, (name, score) in enumerate(ranked_results, start=1):
        tier = get_rank_label(score)
        bar_len = math.floor(score / 5)
        bar = "█" * bar_len + "░" * (20 - bar_len)
        print(f"  #{rank:<5} {name:<28} {score:>10.2f}%  {tier}")
        print(f"         [{bar}] {score:.2f}%")
        print()

    print_divider('═')
    print("\n  DETAILED ANALYSIS")
    print_divider('─')

    for rank, (name, score) in enumerate(ranked_results, start=1):
        tier = get_rank_label(score)
        print(f"\n  Rank #{rank}: {name}")
        print(f"  Score      : {score:.2f}%")
        print(f"  Tier       : {tier}")
        if score >= 70:
            print(f"  Decision   : SHORTLIST — Recommend for immediate interview.")
        elif score >= 45:
            print(f"  Decision   : REVIEW    — Schedule screening call first.")
        elif score >= 20:
            print(f"  Decision   : HOLD      — Consider only if pool is thin.")
        else:
            print(f"  Decision   : REJECT    — Profile does not align with JD.")

    print()
    print_divider('═')
    print(f"  TOP CANDIDATE  : {ranked_results[0][0]} ({ranked_results[0][1]:.2f}%)")
    print(f"  BOTTOM RANKED  : {ranked_results[-1][0]} ({ranked_results[-1][1]:.2f}%)")
    print_divider('═')
    print("  Screening complete. Results generated by TF-IDF + Cosine Similarity.")
    print_divider('═')
    print()


# ─────────────────────────────────────────────────────────────
#  ENTRY POINT
# ─────────────────────────────────────────────────────────────

def main():
    print_header()
    print("\n  Processing resumes against Job Description...")
    print("  Vectorising corpus with TF-IDF (unigrams + bigrams)...\n")
    time_note = "  Building similarity matrix using Cosine Similarity...\n"
    print(time_note)

    ranked_results, vectoriser = build_tfidf_matrix(JOB_DESCRIPTION, RESUMES)

    print_results(ranked_results, vectoriser, RESUMES, JOB_DESCRIPTION)


if __name__ == "__main__":
    main()
input("\n  Press Enter to exit...")
