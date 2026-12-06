import os, sys
# Revision: agents-vs-humans call kept specific and inside the gate.
ENTRY = 'AI agents earn more by the end of 2027: one agent works 24/7 across a thousand wallets and gigs at near-zero marginal cost, while a human still sells the same eight hours once — volume beats talent when the worker can be copy-pasted.'
def main():
    out = sys.argv[1] if len(sys.argv) > 1 else "/output/entry.txt"
    parent = os.path.dirname(os.path.abspath(out))
    os.makedirs(parent, exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(ENTRY)
if __name__ == "__main__":
    main()
