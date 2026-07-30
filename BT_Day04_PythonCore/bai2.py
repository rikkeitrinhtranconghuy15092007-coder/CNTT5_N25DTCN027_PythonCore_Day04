def safe_process_invoice(order_id, raw_total, discount_code, is_vip):
    try:
        # TODO 1: Ép kiểu float(raw_total)
        subtotal = float(raw_total)
        
        # TODO 2: Tính chiết khấu VIP
        discount_rate = 0.0
        if is_vip and discount_code == "VIP10":
            discount_rate = 0.10
        elif is_vip and discount_code == "VIP20":
            discount_rate = 0.20
            
        subtotal_after_discount = subtotal * (1 - discount_rate)
        vat = subtotal_after_discount * 0.10
        final_total = subtotal_after_discount + vat
        
        tier = "HOA DON LON (VIP)" if final_total >= 10000000 else "HOA DON THUONG"
        return final_total, tier
        
    except ValueError:
        print(f"Xu ly loi [{order_id}]: So tien '{raw_total}' khong hop le! Bo qua don hang.")
        return None, "LOI"

orders = [
    {"id": "DH01", "total": "12500000", "discount_code": "VIP10", "is_vip": True},
    {"id": "DH02", "total": "450000", "discount_code": "INVALID", "is_vip": False},
    {"id": "DH03", "total": "ABC_ERROR", "discount_code": "", "is_vip": False}
]

print("=== BAO CAO THUC THI HOA DON ===")
for o in orders:
    tot, t = safe_process_invoice(o["id"], o["total"], o["discount_code"], o["is_vip"])
    if tot:
        print(f"[{o['id']}] Tong thanh toan: {tot:,.0f} VND [{t}]")