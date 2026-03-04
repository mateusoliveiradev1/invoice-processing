import sys
import json
import re

def extract_invoice_data(raw_text):
    # Regex patterns para extração determinística
    invoice_num_pattern = r"(?:Invoice\s*(?:No|Number|#)?\s*[:\-]?\s*)([A-Z0-9\-]+)"
    po_num_pattern = r"(?:PO\s*(?:No|Number|#)?\s*[:\-]?\s*)([A-Z0-9\-]+)"
    total_pattern = r"(?:Total\s*(?:Amount|Due)?\s*[:\-]?\s*\$?\s*)([0-9\,]+\.[0-9]{2})"

    invoice_num = re.search(invoice_num_pattern, raw_text, re.IGNORECASE)
    po_num = re.search(po_num_pattern, raw_text, re.IGNORECASE)
    total = re.search(total_pattern, raw_text, re.IGNORECASE)

    return {
        "invoice_number": invoice_num.group(1) if invoice_num else "NOT_FOUND",
        "po_number": po_num.group(1) if po_num else "NOT_FOUND",
        "total_amount": float(total.group(1).replace(',', '')) if total else 0.0
    }

def audit_against_erp(extracted_data, erp_data):
    discrepancies = []
    po_num = extracted_data['po_number']
    
    if po_num not in erp_data:
        discrepancies.append({
            "type": "PO_NOT_FOUND",
            "severity": "CRITICAL",
            "description": f"A Ordem de Compra (PO) {po_num} não existe no ERP."
        })
        return {"status": "FAILED", "audit_matrix": {}, "discrepancies": discrepancies}

    erp_record = erp_data[po_num]
    audit_matrix = {
        "po_number": {"invoice": po_num, "erp": po_num, "match": True},
        "total_amount": {"invoice": extracted_data['total_amount'], "erp": erp_record['expected_amount'], "match": False}
    }

    if extracted_data['total_amount'] != erp_record['expected_amount']:
        diff = abs(extracted_data['total_amount'] - erp_record['expected_amount'])
        discrepancies.append({
            "type": "AMOUNT_MISMATCH",
            "severity": "HIGH",
            "description": f"Divergência de valores detectada. Fatura: ${extracted_data['total_amount']} | ERP: ${erp_record['expected_amount']} | Diferença: ${diff:.2f}"
        })
    else:
        audit_matrix["total_amount"]["match"] = True

    return {
        "status": "CLEAN" if not discrepancies else "DISCREPANCIES_FOUND",
        "extracted_data": extracted_data,
        "audit_matrix": audit_matrix,
        "discrepancies": discrepancies
    }

if __name__ == "__main__":
    if len(sys.argv) < 3:
        print(json.dumps({"error": "Usage: python process_invoice.py <raw_text_file> <erp_mock_json>"}))
        sys.exit(1)

    try:
        with open(sys.argv[1], 'r') as f:
            raw_text = f.read()
        with open(sys.argv[2], 'r') as f:
            erp_data = json.load(f)

        extracted = extract_invoice_data(raw_text)
        audit_result = audit_against_erp(extracted, erp_data)
        
        # Saída determinística em JSON para o cérebro (SKILL.md) processar
        print(json.dumps(audit_result, indent=2))
        
    except Exception as e:
        print(json.dumps({"error": str(e)}))
        sys.exit(1)
