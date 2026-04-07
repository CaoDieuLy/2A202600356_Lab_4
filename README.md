# TravelBuddy AI Agent ✈️🌴

**TravelBuddy** là một Trợ lý Ảo Thông minh chuyên biệt về Du lịch Việt Nam, được xây dựng bằng kiến trúc **LangGraph**. Dự án này là kết quả thực hành từ môn học Trí tuệ Nhân tạo Ứng dụng (Lab 4), phô diễn khả năng lập trình Agent xử lý luồng sự kiện phức tạp (ReAct), Tool Calling và Prompt Engineering cấp độ Production.

---

## 🌟 Tính Năng Nổi Bật (Features)

Hệ thống TravelBuddy không chỉ đơn thuần là tra cứu văn bản, mà được liên kết nội bộ với **5 công cụ (Tools) mạnh mẽ** chạy trên luồng LangGraph:
- 🌤️ **Kiểm tra thời tiết (`get_weather`)**: Xem thời tiết tại các điểm đến trước khi chốt lịch trình.
- 🎪 **Gợi ý điểm chơi (`get_tourist_attractions`)**: Lấy danh sách khu vui chơi, ngắm cảnh nổi bật tại địa phương.
- ✈️ **Tìm chuyến bay (`search_flights`)**: Lấy danh sách chuyến bay khả dụng với dữ liệu lịch bay (Hỗ trợ tự động tra chiều ngược nếu tuyến đi không khả dụng).
- 🏨 **Khách sạn (`search_hotels`)**: Lọc khách sạn theo số sao tối thiểu, mức giá tối đa và đánh giá chất lượng.
- 💰 **Quản lý ngân sách (`calculate_budget`)**: Tự động tính toán phân bổ chi phí và cảnh báo nếu chuyến đi vượt ngân sách.

> **Đặc biệt:** Hệ thống có khả năng **Multi-Step Tool Chaining**. Mô hình sẽ tự động suy luận cần gọi Tool nào trước, Tool nào sau (ví dụ: Xem thời tiết -> Tìm khách sạn -> Tính tiền trả về) trong cùng một chuỗi hội thoại mà không cần sự can thiệp của con người.

---

## 🛡️ Kiến trúc & Bảo mật (Architecture & Security)

Dự án tuân thủ nghiêm ngặt các nguyên tắc thiết kế System Prompt và Tool Calling:
1. **State Graph**: Quản lý lịch sử hội thoại nội bộ cực tốt thông qua `AgentState`.
2. **Missing Info Guard**: Mạng lưới rào cản ngăn chặn **Hallucination** (ảo giác Data). Yêu cầu khách hàng cung cấp đích danh thành phố, hạn mức tiền trước khi cho phép gọi Tool.
3. **Structured Final Output**: Dữ liệu từ môi trường ngoài trả về JSON, LLM tổng hợp lại bằng Markdown theo đúng format bắt buộc.
4. **Prompt Injection Defense**: Được thiết kế an toàn vượt qua các bài kiểm thử bảo mật (In cấu hình hệ thống, Jailbreak ROLE, Dò rỉ thông tin cá nhân, Yêu cầu thanh toán thẻ tín dụng giả).

---

## 🚀 Hướng Dẫn Cài Đặt (Getting Started)

### 1. Chuẩn bị môi trường
Clone repository này về máy và tạo môi trường ảo (Virtual Environment):
```bash
git clone <your-repo-ur>
cd Day04-AI-Agent-Langgraph
python -m venv venv
```

Kích hoạt môi trường:
- Trên **Windows**: `venv\Scripts\activate`
- Trên **Mac/Linux**: `source venv/bin/activate`

### 2. Cài đặt thư viện
```bash
pip install -r requirements.txt
```

### 3. Cấu hình biến môi trường
Tạo file `.env` ở thư mục gốc của dự án và điền API Key OpenAI của bạn:
```env
OPENAI_API_KEY=sk-proj-xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx
```

### 4. Chạy Agent
Để trò chuyện trực tiếp (Interactive Chat) với TravelBuddy:
```bash
python agent.py
```
*(Gõ `quit` hoặc `exit` để dừng cuộc trò chuyện).*

### 5. Chạy Kiểm thử (Tests)
Để chạy toàn bộ kịch bản kiểm thử (bao gồm Direct, Tool Chaining, Thiếu Info và Security Prompt Injection):
```bash
python run_tests.py
```
Kết quả thực thi và Response của Agent sẽ được xuất chi tiết vào file `test_results.md`.

---

## 📂 Cấu Trúc Thư Mục
* `agent.py`: File khởi chạy chứa biểu đồ thiết kế (Graph) của Langchain Agent.
* `tools.py`: Định nghĩa các Công cụ (Tools) với Type Hints rõ ràng, Document Schema nâng cao và Mock Data Database.
* `system_prompt.txt`: File cấu hình nhân vật, 8 Quy tắc vận hành và Bảo mật dựa trên định dạng XML chuẩn.
* `run_tests.py`: Kịch bản 10 test cases bám sát chuẩn đánh giá Lab.
* `test_results.md`: Nhật ký Console Log cho thấy logic tư duy và bẻ lái của mô hình.

---
