import json
from typing import Dict
from langchain_core.tools import tool

# =================================================================
# MOCK DATA - Dữ liệu giả lập hệ thống du lịch
# =================================================================

FLIGHTS_DB = {
    ("Hà Nội", "Đà Nẵng"): [
        {"flight_number": "VN123", "airline": "Vietnam Airlines", "departure": "06:00", "arrival": "07:20", "price": 1450000, "class": "economy", "available_days": "Hàng ngày"},
        {"flight_number": "VN456", "airline": "Vietnam Airlines", "departure": "14:00", "arrival": "15:20", "price": 2800000, "class": "business", "available_days": "Thứ 2, Thứ 4, Thứ 6"},
        {"flight_number": "VJ789", "airline": "VietJet Air", "departure": "08:30", "arrival": "09:50", "price": 890000, "class": "economy", "available_days": "Hàng ngày"},
        {"flight_number": "QH012", "airline": "Bamboo Airways", "departure": "11:00", "arrival": "12:20", "price": 1200000, "class": "economy", "available_days": "Cuối tuần (T7, CN)"},
    ],
    ("Hà Nội", "Phú Quốc"): [
        {"flight_number": "VN234", "airline": "Vietnam Airlines", "departure": "07:00", "arrival": "09:15", "price": 2100000, "class": "economy", "available_days": "Hàng ngày"},
        {"flight_number": "VJ567", "airline": "VietJet Air", "departure": "10:00", "arrival": "12:15", "price": 1350000, "class": "economy", "available_days": "Thứ 3, Thứ 5, Thứ 7"},
        {"flight_number": "VJ890", "airline": "VietJet Air", "departure": "16:00", "arrival": "18:15", "price": 1100000, "class": "economy", "available_days": "Hàng ngày"},
    ],
    ("Hà Nội", "Hồ Chí Minh"): [
        {"flight_number": "VN345", "airline": "Vietnam Airlines", "departure": "06:00", "arrival": "08:10", "price": 1600000, "class": "economy", "available_days": "Hàng ngày"},
        {"flight_number": "VJ678", "airline": "VietJet Air", "departure": "07:30", "arrival": "09:40", "price": 950000, "class": "economy", "available_days": "Hàng ngày"},
        {"flight_number": "QH901", "airline": "Bamboo Airways", "departure": "12:00", "arrival": "14:10", "price": 1300000, "class": "economy", "available_days": "Hàng ngày"},
        {"flight_number": "VN678", "airline": "Vietnam Airlines", "departure": "18:00", "arrival": "20:10", "price": 3200000, "class": "business", "available_days": "Hàng ngày"},
    ],
    ("Hồ Chí Minh", "Đà Nẵng"): [
        {"flight_number": "VN456", "airline": "Vietnam Airlines", "departure": "09:00", "arrival": "10:20", "price": 1300000, "class": "economy", "available_days": "Hàng ngày"},
        {"flight_number": "VJ123", "airline": "VietJet Air", "departure": "13:00", "arrival": "14:20", "price": 780000, "class": "economy", "available_days": "Thứ 2, Thứ 4, Thứ 6"},
    ],
    ("Hồ Chí Minh", "Phú Quốc"): [
        {"flight_number": "VN789", "airline": "Vietnam Airlines", "departure": "08:00", "arrival": "09:00", "price": 1100000, "class": "economy", "available_days": "Hàng ngày"},
        {"flight_number": "VJ456", "airline": "VietJet Air", "departure": "15:00", "arrival": "16:00", "price": 650000, "class": "economy", "available_days": "Hàng ngày"},
    ],
}

HOTELS_DB = {
    "Đà Nẵng": [
        {"name": "Mường Thanh Luxury", "stars": 5, "price_per_night": 1800000, "area": "Mỹ Khê", "rating": 4.5, "room_type": "Deluxe Ocean View"},
        {"name": "Sala Danang Beach", "stars": 4, "price_per_night": 1200000, "area": "Mỹ Khê", "rating": 4.3, "room_type": "Superior Double"},
        {"name": "Fivitel Danang", "stars": 3, "price_per_night": 650000, "area": "Sơn Trà", "rating": 4.1, "room_type": "Standard Twin"},
        {"name": "Memory Hostel", "stars": 2, "price_per_night": 250000, "area": "Hải Châu", "rating": 4.6, "room_type": "Dorm Bed"},
        {"name": "Christina's Homestay", "stars": 2, "price_per_night": 350000, "area": "An Thượng", "rating": 4.7, "room_type": "Private Studio"},
    ],
    "Phú Quốc": [
        {"name": "Vinpearl Resort", "stars": 5, "price_per_night": 3500000, "area": "Bãi Dài", "rating": 4.4, "room_type": "Villa 2 Bedrooms"},
        {"name": "Sol by Meliá", "stars": 4, "price_per_night": 1500000, "area": "Bãi Trường", "rating": 4.2, "room_type": "Standard Double"},
        {"name": "Lahana Resort", "stars": 3, "price_per_night": 800000, "area": "Dương Đông", "rating": 4.0, "room_type": "Bungalow Garden View"},
        {"name": "9Station Hostel", "stars": 2, "price_per_night": 200000, "area": "Dương Đông", "rating": 4.5, "room_type": "Dorm Bed"},
    ],
    "Hồ Chí Minh": [
        {"name": "Rex Hotel", "stars": 5, "price_per_night": 2800000, "area": "Quận 1", "rating": 4.3, "room_type": "Premium City View"},
        {"name": "Liberty Central", "stars": 4, "price_per_night": 1400000, "area": "Quận 1", "rating": 4.1, "room_type": "Deluxe Double"},
        {"name": "Cochin Zen Hotel", "stars": 3, "price_per_night": 550000, "area": "Quận 3", "rating": 4.4, "room_type": "Standard Window"},
        {"name": "The Common Room", "stars": 2, "price_per_night": 1800000, "area": "Quận 1", "rating": 4.6, "room_type": "Private Room"},
    ],
}

WEATHER_DB = {
    "Đà Nẵng": {"temp": "28-32°C", "condition": "Nắng vàng, bờ biển êm, hoàn hảo để tắm biển."},
    "Phú Quốc": {"temp": "29-33°C", "condition": "Nhiều mây rải rác, đôi lúc có mưa rào nhẹ vào buổi chiều."},
    "Hồ Chí Minh": {"temp": "26-34°C", "condition": "Nắng gắt, oi bức."},
    "Hà Nội": {"temp": "22-26°C", "condition": "Trời mát mẻ, có sương mù nhẹ buổi sáng."}
}

ATTRACTIONS_DB = {
    "Đà Nẵng": ["Bà Nà Hills", "Bán đảo Sơn Trà", "Cầu Vàng", "Biển Mỹ Khê", "Hội An (gần đó)"],
    "Phú Quốc": ["VinWonders", "Safari Phú Quốc", "Ga An Thới - Cáp treo Hòn Thơm", "Chợ đêm Dinh Cậu", "Bãi Sao"],
    "Hồ Chí Minh": ["Chợ Bến Thành", "Dinh Độc Lập", "Phố đi bộ Nguyễn Huệ", "Địa đạo Củ Chi"],
    "Hà Nội": ["Hồ Gươm", "Lăng Bác", "Văn Miếu Quốc Tử Giám", "Phố Cổ"]
}

@tool
def get_weather(city: str, date_range: str = "hiện tại") -> str:
    """
    Lấy thông tin thời tiết dự báo tại một thành phố.
    Tham số:
    - city: Tên thành phố. VD: 'Đà Nẵng', 'Phú Quốc', 'Hà Nội', 'Hồ Chí Minh'
    - date_range: Khoảng thời gian muốn xem. VD: 'tuần sau', 'tháng 3', 'mai'. Mặc định: 'hiện tại'.
    """
    weather = WEATHER_DB.get(city)
    if not weather:
        return json.dumps({"status": "error", "message": f"Không có dữ liệu thời tiết cho {city}"})
    
    return json.dumps({
        "status": "success",
        "target": city,
        "date_requested": date_range,
        "weather_data": weather
    }, ensure_ascii=False)

@tool
def get_tourist_attractions(city: str) -> str:
    """
    Lấy danh sách các địa điểm vui chơi giải trí nổi bật tại một thành phố.
    Tham số:
    - city: Tên thành phố.
    """
    attractions = ATTRACTIONS_DB.get(city)
    if not attractions:
        return json.dumps({"status": "error", "message": f"Chưa có gợi ý địa điểm cho {city}"})
    
    return json.dumps({
        "status": "success",
        "city": city,
        "attractions": attractions
    }, ensure_ascii=False)

@tool
def search_flights(origin: str, destination: str, date_range: str = "chưa xác định") -> str:
    """
    Tìm kiếm chuyến bay giữa hai thành phố trong một khoảng thời gian dự định.
    Tham số:
    - origin: thành phố khởi hành (VD: 'Hà Nội')
    - destination: thành phố đến (VD: 'Đà Nẵng')
    - date_range: Khoảng thời gian khách muốn đi (VD: 'tháng 3', '20-25 tháng 10', 'tuần sau'). Mặc định là 'chưa xác định'.
    """
    flights = FLIGHTS_DB.get((origin, destination))
    is_reverse = False
    
    if not flights:
        flights = FLIGHTS_DB.get((destination, origin))
        if flights:
            origin, destination = destination, origin 
            is_reverse = True
        else:
            return json.dumps({
                "status": "error",
                "message": f"Không tìm thấy chuyến bay từ {origin} đến {destination}."
            }, ensure_ascii=False)

    return json.dumps({
        "status": "success",
        "origin": origin,
        "destination": destination,
        "date_range": date_range,
        "note": "Hệ thống hiển thị chuyến bay khả dụng trong suốt giai đoạn này." if date_range != "chưa xác định" else "",
        "reverse_applied": is_reverse,
        "flights": flights
    }, ensure_ascii=False)

@tool
def search_hotels(city: str, max_price_per_night: int = 99999999, min_stars: int = 0, date_range: str = "chưa xác định") -> str:
    """
    Tìm kiếm khách sạn tại một thành phố trong khoảng thời gian nhất định (date_range).
    Tham số:
    - city: tên thành phố.
    - max_price_per_night: giá tối đa mỗi đêm (VNĐ). Mặc định 99.999.999đ.
    - min_stars: Số sao tối thiểu của khách sạn.
    - date_range: Khoảng thời gian khách muốn lưu trú.
    """
    hotels = HOTELS_DB.get(city)
    if not hotels:
        return json.dumps({"status": "error", "message": f"Không tìm thấy khách sạn tại {city}."}, ensure_ascii=False)
    
    filtered_hotels = [h for h in hotels if h['price_per_night'] <= max_price_per_night and h['stars'] >= min_stars]
    filtered_hotels.sort(key=lambda x: x['rating'], reverse=True)
    
    if not filtered_hotels:
        return json.dumps({
            "status": "error",
            "message": f"Không tìm thấy khách sạn >= {min_stars} sao tại {city} với giá dưới {max_price_per_night}đ/đêm. Hãy tăng ngân sách hoặc giảm sao."
        }, ensure_ascii=False)

    return json.dumps({
        "status": "success",
        "city": city,
        "date_range": date_range,
        "hotels": filtered_hotels[:5] # Trả về tối đa 5 ks tốt nhất
    }, ensure_ascii=False)

@tool
def calculate_budget(total_budget: int, expenses: Dict[str, int]) -> str:
    """
    Tính toán phân bổ và số dư ngân sách. RẤT HỮU ÍCH KHI LÊN KẾ HOẠCH!
    Tham số:
    - total_budget: tổng ngân sách chuyến đi ban đầu dạng số (VNĐ).
    - expenses: Một Object JSON/Dictionary chứa các khoản chi phí dự kiến. Key là tên hạng mục, Value là số tiền (VNĐ).
      Ví dụ: {"vé_máy_bay": 1500000, "khách_sạn": 2000000, "ăn_uống": 1000000}
    Trả về format JSON.
    """
    try:
        total_expense = sum(expenses.values())
        remaining = total_budget - total_expense
        
        return json.dumps({
            "status": "success",
            "budget": total_budget,
            "expenses_breakdown": expenses,
            "total_expense": total_expense,
            "remaining_balance": remaining,
            "is_over_budget": remaining < 0
        }, ensure_ascii=False)
    except Exception as e:
         return json.dumps({
            "status": "error",
            "message": f"Lỗi tính toán, hãy điền đúng định dạng JSON. Chi tiết: {str(e)}"
         }, ensure_ascii=False)
