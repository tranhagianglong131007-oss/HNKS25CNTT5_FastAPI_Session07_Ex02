from fastapi import FastAPI, HTTPException, status

app = FastAPI()

# Dữ liệu dạng List
orders_list = [
    {"id": 1, "code": "SP001", "payment_status": "PAID", "method": "BANK_TRANSFER"},
    {"id": 2, "code": "SP002", "payment_status": "UNPAID", "method": "NONE"}
]

@app.get("/orders/{order_id}/payment")
def get_payment(order_id: int):
    try:
        for order in orders_list:
            if order["id"] == order_id:
                return {
                    "payment_status": order["payment_status"],
                    "method": order["method"]
                }

        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, 
            detail="không tìm thấy sản phẩm"
        )

    except HTTPException:
        raise
    except Exception:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Internal Server Error"
        )
