import sys, re
def extract(text):
    totals = re.findall(r'\$\s*\d+(?:,\d{3})*(?:\.\d{2})?', text)
    pos = re.findall(r'PO-\d+', text.upper())
    print(f"[DETERMINISTIC EXTRACTION] Totals found: {totals} | POs found: {pos}")
if __name__ == "__main__":
    if len(sys.argv) > 1: extract(sys.argv[1])
