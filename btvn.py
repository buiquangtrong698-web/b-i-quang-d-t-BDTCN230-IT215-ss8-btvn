from fastapi import fastapi,HTTPException
from pydantic import BaseModel , Field

app=fastapi()

carriers = [
    {"id": 1, "code": "GHN", "name": "Giao Hang Nhanh", "max_weight_capacity": 5000, "status": "ACTIVE"},
    {"id": 2, "code": "GHTK", "name": "Giao Hang Tiet Kiem", "max_weight_capacity": 3000, "status": "ACTIVE"},
    {"id": 3, "code": "VTP", "name": "Viettel Post", "max_weight_capacity": 10000, "status": "SUSPENDED"}
]

shipments = [
    {
        "id": 1,
        "carrier_id": 1,
        "order_reference": "ORD-2026-001",
        "total_weight": 4200,
        "dispatch_date": "2026-07-01",
        "shift": "MORNING"
    }
]

class carrierscreate(BaseModel):
    id : int 
    code : str
    name : str= Field(...,min=3)
    max_weight_capacity : int = Field(...,gt=0)
    status : str 

class shipmentscreate(BaseModel):
    id : int
    carrier_id : int
    order_reference : str 
    total_weight : int = Field(...,gt=0)
    dispatch_date : str 
    shift : str 



@app.get("/carriers")
def danh_sach():
    return {
        "message" : "danh sách",
        "data" : carriers
    }

@app.get("/carriers/{carrier_id}")
def chi_tiet_danh_sach(carrier_id:int):
    for i in carriers:
        if i["id"] == carrier_id :
            return {
                "message" : "danh sách chi tiết",
                "data" : i
            }

    raise HTTPException(status_code=404,detail="không tìm thấy")

@app.post("/carriers")
def them_doi_tac(carrier:carrierscreate):
    for i in carriers:
        if i["id"] == carrier.code:
            raise HTTPException(status_code=404,detail="id trùng")
        
    if carrier.status not in ["ACTIVE", "INACTIVE", "SUSPENDED"]:
        raise HTTPException(status_code=404,detail="mặc định phải là ACTIVE, INACTIVE, SUSPENDED.")
        
    new_carriers = {
        "id" : carriers.id +1,
        "code" : carrier.code,
        "name" : carrier.name,
        "max_weight_capacity" : carrier.max_weight_capacity,
        "status" : carrier.status
    }

    carriers.append(new_carriers)
    return new_carriers

@app.delete("/carriers/{carrier_id}")
def xoa_doi_van_chuyen(carrier_id:int):
    for i in carriers:
        if i["id"] == carrier_id:
            carriers.remove(i)
            return {
                "message" : "xóa thành công"
            }
    
    raise HTTPException(status_code=404,detail="không tìm thấy id")



@app.post("/shipments")
def them_shipments(shipment:shipmentscreate):
    for i in shipments:
        if i["id"] == shipment.code :
            raise HTTPException(status_code=404,detail="id trùng")
        
    


        





























