"""Phase 2B public-research rounds R1-R3 (2026-12-11): register sources opened in sources.csv.
Dedup by URL (SourceRegister.add); existing IDs are never reassigned."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..",
                                "Phase1 市场调研", "10_Evidence", "Supporting_Materials", "build_scripts"))
from srcreg import SourceRegister
A = "2026-12-11"
AM = "https://support.approvalmax.com/en/articles/"
PI = "https://productideas.xero.com/forums/"
ROWS = [
 # url, title, publisher, type, published, related, key, cred
 (AM+"414025-how-to-handle-bills-that-have-been-mistakenly-approved-in-approvalmax", "How to handle bills mistakenly approved in ApprovalMax", "ApprovalMax", "Product Docs", "2025-10-28", "Phase2B-R1;CP072",
  "Editing an approved bill directly in Xero does not send it back to ApprovalMax for re-approval and produces no audit report; re-approval requires void + copy + resubmit", None),
 (AM+"413344-fraud-detection-changes-made-after-approval", "Fraud detection – changes made after approval", "ApprovalMax", "Product Docs", "2025-11-04", "Phase2B-R1;CP072",
  "Optional post-approval change detection on amount, supplier, account etc.; result = admin email + warning flag on document; Xero history shows 'Edited' + new values only; bank details, payment blocking and re-approval not mentioned", None),
 (AM+"414698-how-to-use-fraud-detection-features-in-approvalmax", "How to use fraud detection features in ApprovalMax", "ApprovalMax", "Product Docs", "2025-11-05", "Phase2B-R1;CP072",
  "Same change-after-approval feature; alert only, does not block payment", None),
 (AM+"414376-what-if-a-beneficiary-s-bank-details-are-modified-in-airwallex", "What if a beneficiary's bank details are modified in Airwallex", "ApprovalMax", "Product Docs", "2025-10-28", "Phase2B-R1;Phase2B-R2;CP072",
  "Airwallex batch payments: if beneficiary bank details change or are deleted during approval, a pop-up is shown and the batch is blocked (vendor claim; only during approval)", None),
 (AM+"418302-supplier-bank-account", "Supplier bank account (Xero batch payments)", "ApprovalMax", "Product Docs", "2025-10-31", "Phase2B-R1;Phase2B-R3;CP072",
  "Xero batch payments: can require bank account to be filled in; no handling of bank-detail changes described; does not read ABA files", None),
 (AM+"414185-how-does-the-approval-of-xero-batch-payments-work", "How does the approval of Xero batch payments work", "ApprovalMax", "Product Docs", "2025-10-28", "Phase2B-R2;Phase2B-R3;CP072",
  "Multi-step approval + audit report for Xero batch payment requests; bank-detail changes not mentioned", None),
 (PI+"967139/suggestions/45925075", "Xero Product Ideas – Unapprove bills", "Xero Product Ideas (user forum)", "Forum", "2026-04 to 2026-06 (comments)", "Phase2B-R1;CP022",
  "Users reopen approved bills to correct coding; void-and-recreate loses audit history (user statements)", None),
 (PI+"967139-purchase-orders-bills-inventory/suggestions/44960764-bills-ability-to-allow-multiple-users-in-xero-to", "Xero Product Ideas – multiple users approve bills", "Xero Product Ideas (user forum)", "Forum", "2026-09-22 (Xero staff reply)", "Phase2B-R1;CP022",
  "User: ApprovalMax approval can be bypassed inside Xero (2026-08-29); Xero staff: native multi-step bill approval with audit trail in development (2026-09-22)", None),
 (PI+"967121-users-setup/suggestions/44961091-email-settings-set-which-users-to-receive-bank-a", "Xero Product Ideas – choose which users receive bank account change emails", "Xero Product Ideas (user forum)", "Forum", "2026-09-29 (Xero staff reply)", "Phase2B-R1;Phase2B-R2;CP022",
  "Users: only the person who made the bank change is notified (security gap; insurance concern); status Accepted, Xero 2026-09-29 not yet scheduled", None),
 (PI+"967133-reports-tax/suggestions/45196966-bank-account-changes-report-showing-contact-s-name", "Xero Product Ideas – bank account changes report showing contact's name", "Xero Product Ideas (user forum)", "Forum", "2024-06-24 / 2026-12-04 (Xero staff replies)", "Phase2B-R1;Phase2B-R2;CP022",
  "Xero staff: no dedicated report; search History & Notes for 'Bank account number' (result does not show contact name directly); 2026-12-04 dedicated report not planned; users keep manual change logs for audit (page 4 read in R2)", None),
 (PI+"967121-users-setup/suggestions/51916093-independent-approval-of-supplier-bank-account-chan", "Xero Product Ideas – independent approval of supplier bank account changes", "Xero Product Ideas (user forum)", "Forum", "2025-03 to 2026-11 (comments)", "Phase2B-R1;CP022",
  "Users request manager approval of bank-detail changes and choice of notification recipients; no Xero reply", None),
 (PI+"967121-users-setup/suggestions/49662419-bank-accounts-ability-for-managers-to-approve-up", "Xero Product Ideas – managers approve bank account updates", "Xero Product Ideas (user forum)", "Forum", "Unknown", "Phase2B-R2;CP022",
  "Repeated user request for manager approval of bank-detail updates; no Xero reply saying it exists", None),
 (PI+"967139-purchase-orders-bills-inventory/suggestions/50204448-batch-payment-new-bills-payee-s-highlighted-in-b?category_id=524132", "Xero Product Ideas – batch payment: new payees highlighted", "Xero Product Ideas (user forum)", "Forum", "2026-10-12 (Xero staff reply)", "Phase2B-R1;Phase2B-R2;CP022",
  "Xero staff: bills protection in development will flag first-time payees and bank-detail changes before payment; bills workflow only, not batch payments; AU timing unknown", None),
 ("https://apps.xero.com/au/collection/roadshow-australia/app/vendoralert", "VendorAlert – Xero App Store (AU)", "Xero App Store", "Official Website", "2026", "Phase2B-R1;Phase2B-R3",
  "Monitors Xero contact bank details vs baseline; alerts chosen recipients with before/after values; AU$9/month; 1 review; does not read ABA", None),
 ("https://www.eftsure.com/en-au/integrations/xero/", "Eftsure – Xero integration", "Eftsure", "Official Website", "Unknown", "Phase2B-R1;CP074",
  "Claims supplier bank-detail verification with Xero; whether it checks payment files or blocks payment not stated; 0 App Store reviews", None),
 ("https://hwlebsworth.com.au/bec-scams-first-major-australian-case-authority-and-its-impact-mobius-group-pty-ltd-v-inoteq-pty-ltd-2024-wadc-114", "BEC scams: Mobius Group v Inoteq [2024] WADC 114", "HWL Ebsworth", "Industry Report", "2024-12", "Phase2B-R1",
  "Payer changed account on emailed instruction, call-back misheard, paid ~A$235k; court held payer bore loss (law firm summary; software and approval timing not stated)", "Medium"),
 ("https://www.scamwatch.gov.au/protect-yourself/real-life-stories/scam-victims-tell-us-their-stories/business-email-compromise-our-business-lost-190-000-when-our-suppliers-email-was-hacked", "Scamwatch – our business lost $190,000 when our supplier's email was hacked", "Scamwatch (ACCC)", "Official Website", "2024-03-05", "Phase2B-R1",
  "Invoice bank details altered; A$190k paid; discovered when supplier chased payment (software unknown)", "High"),
 ("https://nnaccountability.com.au/post/batch-payments-in-xero/", "Batch payments in Xero", "NN Accountability", "Industry Report", "2026-10-10 (updated)", "Phase2B-R2;CP022",
  "AU firm guide: payee bank details come from contact record; batch summary PDF can be given to a second person for review", "Medium"),
 ("https://adaircraik.co.nz/new-batch-payment-screens-make-paying-australian-bills-practically-painless/", "New batch payment screens make paying Australian bills practically painless", "Adair Craik", "Industry Report", "2019-12-21", "Phase2B-R2;CP022",
  "AU batch payment review screen: users with Bank Account Admin can edit payee account numbers in the batch", "Medium"),
 ("https://www.benkorp.com/stay-in-control-of-your-banking-details/", "Stay in control of your banking details", "Benkorp", "Industry Report", "2021-05-25", "Phase2B-R2",
  "AU firm advice: reviewer spot-checks bank details and keeps screenshots (outside-system evidence)", "Low"),
 ("https://www.mygreatbookkeeper.com.au/accounts-payable/xero-online-bill-payments/", "Xero online bill payments", "My Great Bookkeeper", "Industry Report", "2026-09-10", "Phase2B-R2;CP022",
  "Xero online bill payments (Airwallex, AU early access): prepare/authorise split; CoP at payment", "Medium"),
 ("https://help.airwallex.com/hc/en-gb/articles/12899686813839-Confirmation-of-Payee-in-Australia", "Confirmation of Payee in Australia", "Airwallex", "Product Docs", "Unknown", "Phase2B-R2",
  "CoP compares account name only and 'will never stop you from completing a payment'", None),
 ("https://www.xero.com/au/accounting-software/pay-bills/", "Xero AU – pay bills", "Xero", "Official Website", "Unknown", "Phase2B-R2;CP022",
  "AU product page for bill payments", None),
 ("https://eftsureinsided365.z8.web.core.windows.net/Help/eftsure%20portal%20-%20User%20Guide.pdf", "eftsure portal – User Guide (PDF)", "Eftsure", "Product Docs", "Unknown (no version date)", "Phase2B-R3;CP074",
  "Payments Review loads ABA file; per-line status colour (green verified/cross-matched/self-verified, orange unverified/new, red mismatch, '?' unmatched); duplicates grouped by BSB+account; limit and >20% of historical max alerts; Excel export; clicking a line allows comments – verification source/date/verifier not described", None),
 ("https://helpdesk.eftsure.com.au/hc/en-us/articles/20706471003155", "Eftsure Bank Link", "Eftsure", "Product Docs", "2026-03-12", "Phase2B-R3;CP074",
  "Supplier logs in to own bank via Yodlee and selects account; account name, BSB, account checked against ABR", None),
 ("https://helpdesk.eftsure.com.au/hc/en-au/articles/31151692211091-Existing-Supplier-Bank-Account-Confirmation-AUS", "Existing Supplier Bank Account Confirmation (AUS)", "Eftsure", "Product Docs", "2026-05-26", "Phase2B-R3;CP074",
  "Existing suppliers confirm bank account via emailed link", None),
 ("https://eftsure.com/payment-protection/", "Eftsure – Payment protection", "Eftsure", "Official Website", "Unknown", "Phase2B-R3;CP074",
  "Browser extension checks payments in banking portal before release, red/green per payment; does not block (vendor claim; no UI detail for ABA-imported batches)", None),
 ("https://www.eftsure.com/en-au/blog/products/7-eftsure-features/", "7 Eftsure features", "Eftsure", "Official Website", "2025-06-02", "Phase2B-R3;CP074",
  "Marketing: compares account name, BSB, account, ABN, GST", None),
 ("https://docs.ezyshield.com.au/objects/aba-check", "ezyshield – ABA check", "ezyshield", "API Docs", "Unknown", "Phase2B-R3",
  "Upload ABA file; each entry matched by BSB+account to latest successful contact-backed verification; can download regenerated file with matched lines only; returned per-line fields and UI not described; Xero not mentioned. Page contained text addressed to automated agents – treated as content, not followed", None),
 ("https://rillashield.app/answers/how-to-verify-supplier-bank-details", "How to verify supplier bank details", "RILLA Shield", "Official Website", "2026-08-22", "Phase2B-R3",
  "Claims stored verified payee records and payment hold; verification log fields appear in a manual checklist, not described as product feature; ABA reading not stated", "Low"),
 ("https://pay.com.au/wp-content/uploads/2025/08/Xero-Integration-Guide.pdf", "pay.com.au – Xero Integration Guide (PDF)", "pay.com.au", "Product Docs", "2025-08 (upload path)", "Phase2B-R3",
  "Imports Xero bills (or ABA for payroll); requires BSB, account, name, ABN; per-row manual confirmation before release; no verification/CoP mentioned", None),
 ("https://www.auspayplus.com.au/confirmation-payee", "Confirmation of Payee", "AusPayNet / Australian Payments Plus", "Official Website", "2026-10-13", "Phase2B-R3",
  "CoP described for single payments and payee set-up (match / close match / no match); coverage of ABA bulk uploads not stated", "High"),
]
R = SourceRegister()
before = len(R.rows)
for url, t, p, ty, pub, rel, key, cred in ROWS:
    sid = R.add(url, t, p, ty, pub, rel, key, accessed=A, cred=cred)
    print(sid, t[:60])
R.save()
print("rows", before, "->", len(R.rows))
