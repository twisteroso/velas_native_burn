import requests, time

def velas_burn():
    print("Velas — Native Burn Detector (> 500k VLX burned in one tx)")
    seen = set()
    while True:
        r = requests.get("https://explorer.velas.com/api?module=account&action=txlist&address=0x0000000000000000000000000000000000000000&sort=desc")
        for tx in r.json().get("result", [])[:40]:
            h 

            if h in seen: continue
            seen.add(h)

            # Burn = transfer to zero address with no contract creation
            if tx["to"] != "0x0000000000000000000000000000000000000000": continue
            if tx.get("contractAddress"): continue

            value = int(tx["value"]) / 1e18
            if value >= 500_000:
                print(f"NATIVE BURN DETECTED\n"
                      f"{value:,.0f} VLX permanently removed\n"
                      f"From: {tx['from']}\n"
                      f"Tx: https://explorer.velas.com/tx/{h}\n"
                      f"Supply just got tighter.\n"
                      f"{'-'*60}")
        time.sleep(2.8)

if __name__ == "__main__":
    velas_burn()
